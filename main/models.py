
from django.db import models


class User(models.Model):
    ACCOUNT_TYPE_CHOICES = [
        ('Customer', 'Customer'),
        ('Worker', 'Worker'),
    ]

    fullname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    password = models.CharField(max_length=255)
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPE_CHOICES)

    def __str__(self):
        return self.fullname


class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.user.fullname


class Worker(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    skill = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.user.fullname


class Booking(models.Model):
    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='customer_bookings'
    )

    worker = models.ForeignKey(
        Worker,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    work = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    booking_date = models.DateField()
    booking_time = models.TimeField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    workers_required = models.IntegerField(default=1)
    status = models.CharField(max_length=50, default='Pending')

    # Customer destination coordinates
    destination_latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    destination_longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    # Worker's live location
    worker_latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    worker_longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    # Journey tracking
    journey_started = models.BooleanField(default=False)

    journey_started_at = models.DateTimeField(
        null=True,
        blank=True
    )

    last_location_update = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.work
