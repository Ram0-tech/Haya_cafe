from django.db import models
from django.contrib.auth.models import AbstractUser
from random import randint


class Category(models.Model):
    TYPE_CHOICES = [
        ('savory', 'Savory Mains'),
        ('beverage', 'Beverages'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='savory')

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='item')
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')

    def __str__(self):
        return self.name


class Gallery(models.Model):
    image = models.ImageField(upload_to='photos')


class Reservation(models.Model):
    name = models.CharField(max_length=100)
    number_of_people = models.PositiveIntegerField()
    reservation_datetime = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.reservation_datetime.strftime('%Y-%m-%d %H:%M')}"


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name


class User(AbstractUser):
    phone = models.IntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    otp = models.CharField(max_length=10, null=True, blank=True)

    def generate_otp(self):
        otp_number = str(randint(100, 999)) + str(self.id)
        self.otp = otp_number
        self.save()


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    quote = models.TextField()

    STAR_CHOICES = [(i, f"{i} Star{'s' if i > 1 else ''}") for i in range(1, 6)]
    rating = models.PositiveSmallIntegerField(choices=STAR_CHOICES, default=5)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.role})"


class Event(models.Model):
    EVENT_TYPES = [
        ('birthday', 'Birthday Party'),
        ('anniversary', 'Anniversary'),
        ('corporate', 'Corporate Event'),
        ('custom', 'Custom Celebration'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES, default='custom')
    date = models.DateField(blank=True, null=True)
    time = models.TimeField(blank=True, null=True)
    location = models.CharField(max_length=255, default='Haya Café')
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.event_type})"
