from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, timedelta
from decimal import Decimal

from dealership.models import UserProfile, Car, Customer, Staff, Sale, Service


class Command(BaseCommand):
    help = 'Seed the database with sample data for the Car Dealer Management System'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@autodealer.com',
                password='admin123',
                first_name='System',
                last_name='Administrator',
            )
            admin.profile.role = 'admin'
            admin.profile.save()
            self.stdout.write(self.style.SUCCESS('Created admin user (admin / admin123)'))
        else:
            admin = User.objects.get(username='admin')
            self.stdout.write('Admin user already exists.')

        # Create manager user
        if not User.objects.filter(username='manager').exists():
            manager_user = User.objects.create_user(
                username='manager',
                email='manager@autodealer.com',
                password='manager123',
                first_name='Sarah',
                last_name='Manager',
            )
            manager_user.profile.role = 'manager'
            manager_user.profile.save()

        # Create salesperson user
        if not User.objects.filter(username='sales').exists():
            sales_user = User.objects.create_user(
                username='sales',
                email='sales@autodealer.com',
                password='sales123',
                first_name='Tom',
                last_name='Sales',
            )
            sales_user.profile.role = 'salesperson'
            sales_user.profile.save()

        if Car.objects.exists():
            self.stdout.write(self.style.WARNING('Sample data already exists. Skipping.'))
            return

        # Staff
        staff_data = [
            ('James', 'Wilson', 'Sales Manager', '07700900101', 'james.wilson@autodealer.com'),
            ('Emily', 'Clark', 'Sales Executive', '07700900102', 'emily.clark@autodealer.com'),
            ('Michael', 'Brown', 'Sales Executive', '07700900103', 'michael.brown@autodealer.com'),
            ('Lisa', 'Taylor', 'Service Advisor', '07700900104', 'lisa.taylor@autodealer.com'),
            ('David', 'Anderson', 'Finance Manager', '07700900105', 'david.anderson@autodealer.com'),
        ]
        staff_members = []
        for first, last, title, phone, email in staff_data:
            staff_members.append(Staff.objects.create(
                first_name=first, last_name=last, job_title=title,
                phone=phone, email=email,
            ))

        # Customers
        customer_data = [
            ('John', 'Smith', '42 High Street', 'London', 'SW1A 1AA', '07700900201', 'john.smith@email.com'),
            ('Jane', 'Doe', '15 Oak Avenue', 'Manchester', 'M1 2AB', '07700900202', 'jane.doe@email.com'),
            ('Robert', 'Johnson', '8 Park Road', 'Birmingham', 'B1 3CD', '07700900203', 'robert.j@email.com'),
            ('Alice', 'Williams', '23 Church Lane', 'Leeds', 'LS1 4EF', '07700900204', 'alice.w@email.com'),
            ('Chris', 'Davies', '56 Station Road', 'Bristol', 'BS1 5GH', '07700900205', 'chris.d@email.com'),
            ('Emma', 'Thomas', '91 Mill Street', 'Liverpool', 'L1 6IJ', '07700900206', 'emma.t@email.com'),
        ]
        customers = []
        for first, last, addr, city, postcode, phone, email in customer_data:
            customers.append(Customer.objects.create(
                first_name=first, last_name=last, address=addr,
                city=city, postcode=postcode, phone=phone, email=email,
            ))

        # Cars
        cars_data = [
            ('BMW', '3 Series', 2022, 'Black', 15000, 'Petrol', 'Automatic', Decimal('28500.00'), 'Available'),
            ('Audi', 'A4', 2021, 'Silver', 22000, 'Diesel', 'Automatic', Decimal('24999.00'), 'Available'),
            ('Mercedes-Benz', 'C-Class', 2023, 'White', 8000, 'Petrol', 'Automatic', Decimal('35999.00'), 'Available'),
            ('Ford', 'Focus', 2020, 'Blue', 35000, 'Petrol', 'Manual', Decimal('12999.00'), 'Available'),
            ('Volkswagen', 'Golf', 2022, 'Grey', 18000, 'Petrol', 'Manual', Decimal('19999.00'), 'Available'),
            ('Toyota', 'Corolla', 2023, 'Red', 5000, 'Hybrid', 'Automatic', Decimal('22999.00'), 'Available'),
            ('Honda', 'Civic', 2021, 'White', 28000, 'Petrol', 'Manual', Decimal('17500.00'), 'Available'),
            ('Nissan', 'Qashqai', 2022, 'Black', 12000, 'Diesel', 'Manual', Decimal('21500.00'), 'Available'),
            ('Tesla', 'Model 3', 2023, 'Blue', 10000, 'Electric', 'Automatic', Decimal('42000.00'), 'Available'),
            ('Range Rover', 'Evoque', 2021, 'Green', 25000, 'Diesel', 'Automatic', Decimal('38500.00'), 'Sold'),
            ('BMW', 'X5', 2020, 'Black', 40000, 'Diesel', 'Automatic', Decimal('32000.00'), 'Sold'),
            ('Audi', 'Q5', 2022, 'Grey', 15000, 'Petrol', 'Automatic', Decimal('34500.00'), 'Sold'),
        ]
        cars = []
        today = date.today()
        for i, (make, model, year, colour, mileage, fuel, trans, price, status) in enumerate(cars_data):
            cars.append(Car.objects.create(
                make=make, model=model, year=year, colour=colour,
                mileage=mileage, fuel_type=fuel, transmission=trans,
                price=price, status=status,
                purchase_date=today - timedelta(days=90 + i * 10),
            ))

        # Sales (for sold cars)
        sold_cars = [c for c in cars if c.status == 'Sold']
        sale_dates = [today - timedelta(days=30), today - timedelta(days=45), today - timedelta(days=60)]
        for i, car in enumerate(sold_cars):
            Sale.objects.create(
                car=car,
                customer=customers[i],
                staff=staff_members[i % 3],
                sale_date=sale_dates[i],
                sale_price=car.price,
                payment_method=['Finance', 'Cash', 'Bank Transfer'][i],
            )

        # Services
        service_types = ['MOT', 'Service', 'Oil Change', 'Tyres', 'Brakes', 'Inspection']
        for i, car in enumerate(cars[:8]):
            Service.objects.create(
                car=car,
                staff=staff_members[3],
                service_date=today - timedelta(days=20 + i * 5),
                service_type=service_types[i % len(service_types)],
                service_cost=Decimal(str(50 + i * 25)),
                notes=f'Routine {service_types[i % len(service_types)].lower()} completed.',
            )

        # Upcoming services
        for i, car in enumerate(cars[2:5]):
            Service.objects.create(
                car=car,
                staff=staff_members[3],
                service_date=today + timedelta(days=7 + i * 10),
                service_type='Service',
                service_cost=Decimal('199.00'),
                notes='Scheduled annual service.',
            )

        self.stdout.write(self.style.SUCCESS(
            f'Seeded: {Car.objects.count()} cars, {Customer.objects.count()} customers, '
            f'{Staff.objects.count()} staff, {Sale.objects.count()} sales, '
            f'{Service.objects.count()} services'
        ))
