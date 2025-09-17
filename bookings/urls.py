from django.urls import path
from .views import TherapyListView, DoctorListView, DoctorAvailabilityView, BookAppointmentView
from .views import AppointmentDetailView, TherapyDetailView, DoctorDetailView

urlpatterns = [
    path("therapies/", TherapyListView.as_view(), name="therapy-list"),
    path("doctors/", DoctorListView.as_view(), name="doctor-list"),
    path("doctors/<int:doctor_id>/availability/", DoctorAvailabilityView.as_view(), name="doctor-availability"),
    path("appointments/", BookAppointmentView.as_view(), name="book-appointment"),
    path("appointments/<int:pk>/", AppointmentDetailView.as_view(), name="appointment-detail"),
    path("therapies/<int:pk>/", TherapyDetailView.as_view(), name="therapy-detail"),
    path("doctors/<int:pk>/", DoctorDetailView.as_view(), name="doctor-detail"),


   
]
