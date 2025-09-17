from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, PatientProfile, DoctorProfile, ChemistProfile

class UserAdmin(BaseUserAdmin):
    list_display = ("email", "full_name", "mobile_number", "role", "is_staff", "is_superuser")
    search_fields = ("email", "full_name", "mobile_number")
    ordering = ("email",)
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("full_name", "mobile_number", "date_of_birth", "role")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "full_name", "mobile_number", "password1", "password2", "role"),
        }),
    )
    readonly_fields = ("created_at", "updated_at")

admin.site.register(User, UserAdmin)
admin.site.register(PatientProfile)
admin.site.register(DoctorProfile)
admin.site.register(ChemistProfile)
