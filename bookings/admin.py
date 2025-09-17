from django.contrib import admin
from .models import Therapy, DoctorAvailability, Appointment

@admin.register(Therapy)
class TherapyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "duration_days")

@admin.register(DoctorAvailability)
class DoctorAvailabilityAdmin(admin.ModelAdmin):
    list_display = ("id", "doctor", "date", "start_time", "end_time", "is_available")
    list_filter = ("date", "doctor", "is_available")

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "doctor", "therapy", "date", "start_time", "status")
    list_filter = ("status", "date")
