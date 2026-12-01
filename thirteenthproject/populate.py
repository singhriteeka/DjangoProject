from faker import Faker
import os,django,random
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'thirteenthproject.settings')
django.setup()

from twelve_secproject.models import Book
fake=Faker()

n=int(input('Enter N:'))
for i in range(n):
    Book.objects.create(
        title="".join(fake.text().split()[:4]),
        author=fake.name(),
        price=random.randint(100,1000),
        rating=random.randint(0,5),
        publication_date=fake.date(),
        email=fake.email()
    )

