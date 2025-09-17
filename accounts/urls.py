from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    RegisterPatientView,
    RegisterDoctorView,
    RegisterChemistView,
    LoginView,
    UserProfileView,
    PatientDashboardView,
    DoctorDashboardView,
    ChemistDashboardView,
)

urlpatterns = [
    # Registration
    path("auth/register/patient/", RegisterPatientView.as_view(), name="register-patient"),
    path("auth/register/doctor/", RegisterDoctorView.as_view(), name="register-doctor"),
    path("auth/register/chemist/", RegisterChemistView.as_view(), name="register-chemist"),

    # Auth
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("auth/profile/", UserProfileView.as_view(), name="user-profile"),

    # Dashboards (role-based)
    path("patient/dashboard/", PatientDashboardView.as_view(), name="patient-dashboard"),
    path("doctor/dashboard/", DoctorDashboardView.as_view(), name="doctor-dashboard"),
    path("chemist/dashboard/", ChemistDashboardView.as_view(), name="chemist-dashboard"),
]

