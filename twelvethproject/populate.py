from faker import Faker
import django,os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'twelvethproject.settings')
django.setup()

from testapp.models import Student
faker=Faker()
n=int(input('enter N:'))

for _ in range(n):
    Student.objects.create(
        name=faker.name(),
        address=faker.address(),
        branch=faker.random_element(elements=('CSE', 'ITM')),
        email=faker.email(),
        phone=faker.numerify(text='##########'),
        dob=faker.date_of_birth(minimum_age=18, maximum_age=25)

    )

    print(f'{n} students created successfully!')