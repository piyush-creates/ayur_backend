from rest_framework import serializers
from .models import Therapy, DoctorAvailability, Appointment
from accounts.models import DoctorProfile

class TherapySerializer(serializers.ModelSerializer):
    class Meta:
        model = Therapy
        fields = "__all__"

class DoctorSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="user.full_name", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = DoctorProfile
        fields = ["id", "full_name","email", "specialization", "clinic_hospital_name", "degree", "license_number"]

class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAvailability
        fields = "__all__"

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = "__all__"
        read_only_fields = ["patient", "status"]
