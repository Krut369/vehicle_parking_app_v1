from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User, ParkingLot, ParkingSpot, Reservation
from datetime import datetime
from flask_restful import Resource, Api

def init_routes(app):
    api = Api(app)

    @app.route('/')
    def index():
        return redirect(url_for('login'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            user = User.query.filter_by(username=username).first()
            if user and user.password == password:
                login_user(user)
                if user.is_admin:
                    return redirect(url_for('admin_dashboard'))
                else:
                    return redirect(url_for('user_dashboard'))
            else:
                flash('Invalid username or password')
        return render_template('login.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            is_admin = 'is_admin' in request.form  # True if checkbox is checked

            # Store password directly (no hashing)
            user = User(username=username, password=password, is_admin=is_admin)
            db.session.add(user)
            db.session.commit()
            flash('Registration successful! Please log in.')
            return redirect(url_for('login'))
        return render_template('register.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        return redirect(url_for('login'))

    @app.route('/admin/dashboard')
    @login_required
    def admin_dashboard():
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        summary = (
            db.session.query(
                ParkingLot.prime_location_name,
                db.func.count(Reservation.id).label('total_reservations'),
                db.func.coalesce(db.func.sum(Reservation.parking_cost), 0).label('total_revenue')
            )
            .outerjoin(ParkingSpot, ParkingSpot.lot_id == ParkingLot.id)
            .outerjoin(Reservation, Reservation.spot_id == ParkingSpot.id)
            .group_by(ParkingLot.id)
            .all()
        )
        # Prepare data for Chart.js
        lot_names = [row[0] for row in summary]
        total_revenues = [float(row[2]) for row in summary]
        return render_template(
            'admin_dashboard.html',
            summary=summary,
            lot_names=lot_names,
            total_revenues=total_revenues
        )

    @app.route('/admin/manage_lots', methods=['GET', 'POST'])
    @login_required
    def manage_lots():
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        if request.method == 'POST':
            prime_location_name = request.form.get('prime_location_name')
            price = request.form.get('price')
            address = request.form.get('address')
            pin_code = request.form.get('pin_code')
            maximum_number_of_spots = int(request.form.get('maximum_number_of_spots'))
            lot = ParkingLot(
                prime_location_name=prime_location_name,
                price=price,
                address=address,
                pin_code=pin_code,
                maximum_number_of_spots=maximum_number_of_spots
            )
            db.session.add(lot)
            db.session.commit()
            for i in range(maximum_number_of_spots):
                spot = ParkingSpot(lot_id=lot.id, status='A')
                db.session.add(spot)
            db.session.commit()
            flash('Parking lot created successfully')
            return redirect(url_for('manage_lots'))
        lots = ParkingLot.query.all()
        return render_template('manage_lots.html', lots=lots)

    @app.route('/admin/delete_lot/<int:lot_id>')
    @login_required
    def delete_lot(lot_id):
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        lot = ParkingLot.query.get_or_404(lot_id)
        if any(spot.status == 'O' for spot in lot.spots):
            flash('Cannot delete lot with occupied spots')
        else:
            db.session.delete(lot)
            db.session.commit()
            flash('Parking lot deleted successfully')
        return redirect(url_for('manage_lots'))

    @app.route('/admin/view_spots/<int:lot_id>')
    @login_required
    def view_spots(lot_id):
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        lot = ParkingLot.query.get_or_404(lot_id)
        return render_template('view_spots.html', parking_lot=lot)

    @app.route('/admin/view_users')
    @login_required
    def view_users():
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        users = User.query.all()
        return render_template('view_users.html', users=users)

    @app.route('/admin/edit_user/<int:user_id>', methods=['GET', 'POST'])
    @login_required
    def edit_user(user_id):
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        user = User.query.get_or_404(user_id)
        if request.method == 'POST':
            user.username = request.form['username']
            user.is_admin = 'is_admin' in request.form
            db.session.commit()
            flash('User updated successfully!')
            return redirect(url_for('view_users'))
        return render_template('edit_user.html', user=user)

    @app.route('/admin/delete_user/<int:user_id>', methods=['POST', 'GET'])
    @login_required
    def delete_user(user_id):
        if not current_user.is_admin:
            return redirect(url_for('user_dashboard'))
        user = User.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully!')
        return redirect(url_for('view_users'))

    @app.route('/user/dashboard')
    @login_required
    def user_dashboard():
        lots = ParkingLot.query.all()
        # Explicit join conditions to avoid ambiguity
        reservations = (
            db.session.query(Reservation, ParkingSpot, ParkingLot)
            .join(ParkingSpot, Reservation.spot_id == ParkingSpot.id)
            .join(ParkingLot, ParkingSpot.lot_id == ParkingLot.id)
            .filter(Reservation.user_id == current_user.id)
            .order_by(Reservation.parking_timestamp.desc())
            .all()
        )
        return render_template('user_dashboard.html', lots=lots, reservations=reservations)

    @app.route('/book_spot', methods=['POST'])
    @login_required
    def book_spot():
        lot_id = request.form.get('lot_id')
        if not lot_id:
            flash('Please select a parking lot.')
            return redirect(url_for('user_dashboard'))
        # Find an available spot in the selected lot
        spot = ParkingSpot.query.filter_by(lot_id=lot_id, status='A').first()
        if not spot:
            flash('No available spots in this lot.')
            return redirect(url_for('user_dashboard'))
        # Reserve the spot
        spot.status = 'O'
        reservation = Reservation(
            user_id=current_user.id,
            spot_id=spot.id,
            parking_timestamp=datetime.utcnow()
        )
        db.session.add(reservation)
        db.session.commit()
        flash('Spot booked successfully!')
        return redirect(url_for('user_dashboard'))

    @app.route('/edit_lot/<int:lot_id>', methods=['GET', 'POST'])
    def edit_lot(lot_id):
        # Your edit logic here
        pass

    @app.route('/release_spot/<int:reservation_id>', methods=['POST'])
    @login_required
    def release_spot(reservation_id):
        reservation = Reservation.query.get_or_404(reservation_id)
        if reservation.user_id != current_user.id or reservation.leaving_timestamp:
            flash('Invalid operation.')
            return redirect(url_for('user_dashboard'))
        reservation.leaving_timestamp = datetime.utcnow()
        # Calculate cost (example: price * hours)
        hours = (reservation.leaving_timestamp - reservation.parking_timestamp).total_seconds() / 3600
        reservation.parking_cost = reservation.spot.lot.price * max(1, hours)
        reservation.spot.status = 'A'
        db.session.commit()
        flash('Spot released successfully!')
        return redirect(url_for('user_dashboard'))
