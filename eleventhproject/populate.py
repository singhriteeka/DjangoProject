from faker import Faker

import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eleventhproject.settings')

faker= Faker()

for _ in range(int(input('Enter N:'))):
    django.setup()
    from college.models import student

    fake_name=fake.name()
    fake_email=fale.email()
    fake_phone=fake.phone()
    fake_address=fake.address()
    fake_dob=fake.date_of_birth()

    student.objects.get_or_create(
        name=fake_name,
        email=fake_email,
        phone=fake_phone,
        address=fake_address,
        dob=fake_dob
    )


