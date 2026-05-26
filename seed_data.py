"""
Seed initial data for UniPark
Run with: python manage.py shell -c "exec(open('seed_data.py').read())"
"""
from django.contrib.auth.models import User
from accounts.models import CampusUserProfile, Student, Faculty, Staff, Guard, Car
from parking.models import ParkingZone, QRCode
from schedule.models import Building, Room
import pyotp


print("=" * 60)
print("🌱 Seeding UniPark Database...")
print("=" * 60)

# ==================== ZONES ====================
print("\n📍 Creating Parking Zones...")
zones_data = [
    ('A', 'Main Entrance Zone', 'GENERAL', 60, 'Closest to administration building'),
    ('B', 'East Wing Zone', 'GENERAL', 50, 'Near classrooms'),
    ('C', 'West Wing Zone', 'GENERAL', 45, 'Faculty preferred'),
    ('D', 'Back Lot Zone', 'GENERAL', 70, 'Largest capacity'),
    ('V', 'Visitor Zone', 'VISITOR', 15, 'For external visitors only'),
]
for code, name, ztype, cap, desc in zones_data:
    zone, created = ParkingZone.objects.get_or_create(
        code=code,
        defaults={'name': name, 'zone_type': ztype, 'capacity': cap, 'description': desc}
    )
    status = '✅ Created' if created else '⏭️  Exists'
    print(f'   {status}: Zone {code} ({cap} spots)')

# ==================== BUILDINGS ====================
print("\n🏢 Creating Buildings...")
buildings_data = [
    ('BPA', 'Bloc Pédagogique A'),
    ('BPB', 'Bloc Pédagogique B'),
    ('BIF', 'Bâtiment Informatique'),
    ('CCB', 'Centre de Calcul'),
]
for code, name in buildings_data:
    b, created = Building.objects.get_or_create(code=code, defaults={'name': name})
    status = '✅ Created' if created else '⏭️  Exists'
    print(f'   {status}: {code} - {name}')

# ==================== ROOMS ====================
print("\n🚪 Creating Rooms...")
bpa = Building.objects.get(code='BPA')
bpb = Building.objects.get(code='BPB')
bif = Building.objects.get(code='BIF')
ccb = Building.objects.get(code='CCB')

rooms_config = [
    # Bloc A → Zone A
    *[(f'Salle {i:02d}', bpa, 'A') for i in range(1, 9)],
    # Bloc B → Zone B
    *[(f'Salle {i:02d}', bpb, 'B') for i in range(9, 16)],
    # Building Info → Zone C
    *[(f'Salle {i:02d}', bif, 'C') for i in range(16, 23)],
    # CCB → Zone D
    *[(f'Salle {i:02d}', bif, 'D') for i in range(23, 31)],
    # Computer Centers
    ('CC1', ccb, 'A'),
    ('CC2', ccb, 'B'),
    ('CC3', ccb, 'C'),
    ('CC4', ccb, 'D'),
]
for name, building, zone in rooms_config:
    r, created = Room.objects.get_or_create(
        name=name,
        defaults={'building': building, 'nearest_zone_code': zone}
    )
    if created:
        print(f'   ✅ {name} → Zone {zone}')

# ==================== TEST USERS ====================
print("\n👥 Creating Test Users...")

# Helper: ensure QR Code for profile
def ensure_qr(profile):
    QRCode.objects.get_or_create(
        profile=profile,
        defaults={'secret_key': pyotp.random_base32()}
    )

# Admin (already exists from createsuperuser, but check)
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@unipark.dz', 'admin12345')
    print('   ✅ Superuser: admin / admin12345')

# Student 1: Sara
sara_user, c = User.objects.get_or_create(
    username='sara',
    defaults={'email': 'sara@univ-tebessa.dz', 'first_name': 'Sara', 'last_name': 'Mahmoudi'}
)
if c:
    sara_user.set_password('Test1234')
    sara_user.save()
    sara_profile = CampusUserProfile.objects.create(
        user=sara_user, phone='0666789012', role='STUDENT', status='ACTIVE', must_change_password=False
    )
    Student.objects.create(
        profile=sara_profile, registration_number='202087654',
        department='Computer Science', year=3, speciality='Information Systems'
    )
    Car.objects.create(profile=sara_profile, plate_number='999-888-77', brand='Peugeot', model='208', color='Red')
    ensure_qr(sara_profile)
    print('   ✅ Student: sara / Test1234 (Sara Mahmoudi)')

# Student 2: Ahmed
ahmed_user, c = User.objects.get_or_create(
    username='ahmed',
    defaults={'email': 'ahmed@univ-tebessa.dz', 'first_name': 'Ahmed', 'last_name': 'Benali'}
)
if c:
    ahmed_user.set_password('Test1234')
    ahmed_user.save()
    ahmed_profile = CampusUserProfile.objects.create(
        user=ahmed_user, phone='0555123456', role='STUDENT', status='ACTIVE', must_change_password=False
    )
    Student.objects.create(
        profile=ahmed_profile, registration_number='201912345',
        department='Computer Science', year=3, speciality='Information Systems'
    )
    Car.objects.create(profile=ahmed_profile, plate_number='123-456-78', brand='Renault', model='Symbol', color='White')
    ensure_qr(ahmed_profile)
    print('   ✅ Student: ahmed / Test1234 (Ahmed Benali)')

# Faculty 1: Prof. Khaled
khaled_user, c = User.objects.get_or_create(
    username='khaled',
    defaults={'email': 'khaled@univ-tebessa.dz', 'first_name': 'Khaled', 'last_name': 'Brahimi'}
)
if c:
    khaled_user.set_password('Test1234')
    khaled_user.save()
    khaled_profile = CampusUserProfile.objects.create(
        user=khaled_user, phone='0777111222', role='FACULTY', status='ACTIVE', must_change_password=False
    )
    Faculty.objects.create(
        profile=khaled_profile, employee_id='F1001',
        department='Computer Science', title='Professor'
    )
    Car.objects.create(profile=khaled_profile, plate_number='555-444-33', brand='Volkswagen', model='Passat', color='Black')
    ensure_qr(khaled_profile)
    print('   ✅ Faculty: khaled / Test1234 (Prof. Khaled Brahimi)')

# Staff 1: Fatima
fatima_user, c = User.objects.get_or_create(
    username='fatima',
    defaults={'email': 'fatima@univ-tebessa.dz', 'first_name': 'Fatima', 'last_name': 'Saadi'}
)
if c:
    fatima_user.set_password('Test1234')
    fatima_user.save()
    fatima_profile = CampusUserProfile.objects.create(
        user=fatima_user, phone='0666999888', role='STAFF', status='ACTIVE', must_change_password=False
    )
    Staff.objects.create(
        profile=fatima_profile, employee_id='S2001',
        department='Administration', position='Secretary'
    )
    Car.objects.create(profile=fatima_profile, plate_number='111-222-33', brand='Citroen', model='C3', color='Blue')
    ensure_qr(fatima_profile)
    print('   ✅ Staff: fatima / Test1234 (Fatima Saadi)')

# Guard 1: Omar
omar_user, c = User.objects.get_or_create(
    username='omar',
    defaults={'email': 'omar@univ-tebessa.dz', 'first_name': 'Omar', 'last_name': 'Hamidi'}
)
if c:
    omar_user.set_password('Test1234')
    omar_user.save()
    Guard.objects.create(
        user=omar_user, employee_id='G3001',
        phone='0555888999', is_on_duty=True
    )
    print('   ✅ Guard: omar / Test1234 (Omar Hamidi)')

print("\n" + "=" * 60)
print("✅ Database seeded successfully!")
print("=" * 60)
print("\n📋 Login Credentials:")
print("   Admin:    admin   / admin12345")
print("   Student:  sara    / Test1234")
print("   Student:  ahmed   / Test1234")
print("   Faculty:  khaled  / Test1234")
print("   Staff:    fatima  / Test1234")
print("   Guard:    omar    / Test1234")
print("\n🚀 Run: python manage.py runserver 9000")
print("🌐 Visit: http://127.0.0.1:9000/")
print("=" * 60)
