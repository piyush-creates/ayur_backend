from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser, PermissionsMixin, BaseUserManager
)
from django.utils import timezone

class UserManager(BaseUserManager):
    def create_user(self, email, full_name, mobile_number, password=None, role="PATIENT", **extra_fields):
        if not email:
            raise ValueError("Users must have an email address")
        if not mobile_number:
            raise ValueError("Users must have a mobile number")
        email = self.normalize_email(email)
        user = self.model(email=email, full_name=full_name, mobile_number=mobile_number, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, mobile_number, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, full_name, mobile_number, password, role="ADMIN", **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = [
        ("PATIENT", "Patient"),
        ("DOCTOR", "Doctor"),
        ("CHEMIST", "Chemist"),
        ("ADMIN", "Admin"),
    ]

    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    mobile_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField(null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="PATIENT")

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name", "mobile_number"]

    def __str__(self):
        return f"{self.full_name} ({self.email})"


class PatientProfile(models.Model):
    GENDER_CHOICES = [
        ("MALE", "Male"),
        ("FEMALE", "Female"),
        ("OTHER", "Other"),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="patient_profile")
    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    medical_history = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"PatientProfile: {self.user.email}"


class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="doctor_profile")
    clinic_hospital_name = models.CharField(max_length=255, blank=True)
    license_number = models.CharField(max_length=255, blank=True)
    specialization = models.CharField(max_length=255, blank=True)
    degree = models.CharField(max_length=255, blank=True)
    degree_document = models.FileField(upload_to="documents/degrees/", blank=True, null=True)

    # NIC details
    name_of_nic = models.CharField(max_length=255, blank=True)
    nic_number = models.CharField(max_length=255, blank=True)
    address_on_nic = models.TextField(blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    nic_document = models.FileField(upload_to="documents/nic/", blank=True, null=True)

    def __str__(self):
        return f"DoctorProfile: {self.user.email}"


class ChemistProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="chemist_profile")
    pharmacy_name = models.CharField(max_length=255, blank=True)
    drug_license_number = models.CharField(max_length=255, blank=True)
    gst_number = models.CharField(max_length=255, blank=True)
    license_image = models.FileField(upload_to="documents/licenses/", blank=True, null=True)

    def __str__(self):
        return f"ChemistProfile: {self.user.email}"
