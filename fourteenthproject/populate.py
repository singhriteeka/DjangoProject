from faker import Faker
import django,os,random
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fourteenthproject.settings')
django.setup()
from delete.models import Dress

fake=Faker()

n=int(input('Enter the N:'))
for i in range(n):
    Dress.objects.create(
        name=fake.name(),
        cost=random.randint(100,1000),
        rating=random.randint(0,5),
        email=fake.email(),
        phone=fake.phone_number()
    )