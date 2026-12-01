from faker import Faker
import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'model_project.settings')
django.setup()
from testapp.models import Student
fake = Faker()
n = int(input('Enter N:'))
for _ in range(n) :
    Student.objects.create(
        name=fake.name(),
        dob=fake.date_of_birth(),
        phone=fake.phone_number(),
        address=fake.city(),
        email=fake.email(),
        branch='ITM'
    )

print(f'{n} records inserted successfully.')