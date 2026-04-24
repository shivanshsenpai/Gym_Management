from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.utils import timezone

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin')
        ('MEMBER', 'Member'),
    )
    role= models,models.CharField( max_length=20, choices=ROLE_CHOICES, default='MEMBER')

    def __str__(self):
        return f"{self.username} ({self.role})"
        
class MembershipPlan(models.Model):
    name = models.CharField(max_length=100)
    duration_months = models.PositiveIntegerField()
    fee = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField(blank=True)
    

    def __str__(self):
        return f"{self.name} - {self.duration_months} months - ₹{self.fee}"
class Trainer(models.Model):
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    specialization = models.CharField(max_length=100)
    shift_timing = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.specialization}"

class MemberProfile(models.Model):
    GENDER_CHOICES = (
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
        ('OTHER', 'Other')
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='member_profile')

    full_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField
    mobile = models.CharField(max_length=15)
    
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES,null=True, blank=True)

    address= models.TextField(blank=True)

    join_date = models.DateField(default=timezone.now)

    plan = models.ForeignKey(MembershipPlan, on_delete=models.SET_NULL, null=True, blank=True,related_name='members')

    trainer=models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True, blank=True, related_name='members')

    membership_start = models.DateField(null=True, blank=True)
    membership_end = models.DateField(null=True, blank=True)
    def __str__(self):
        return f"{self.full_name} - {self.user.username}"

class Equipment(models.Model):
    name = models.CharField(max_length=100)
    units = models.PositiveIntegerField(default=1)
    description = models.TextField(blank=True)
    puchase_date = models.DateField(null=True, blank=True)
    price= models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return f"{self.name} (Quantity: {self.units})"

class Payment(models.Model):
    PAYMENT_MODE_CHOICES = (
        ('CASH', 'Cash'),
        ('ONLINE', 'Online Transfer'),
    )
    PAYMENT_STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    )
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name='payments')
    Plan= models.ForeignKey(MembershipPlan, on_delete=models.SET_NULL, null=True, blank=True)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='PENDING')
    payment_date = models.DateField(default=timezone.now)
    payment_mode = models.CharField(max_length=50, choices=PAYMENT_MODE_CHOICES)
    notes=models.TextField(blank=True)
    def __str__(self):
        return f"Payment of ₹{self.amount} by {self.member.full_name} on {self.payment_date}"
    
