from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Therapy, DoctorAvailability, Appointment
from accounts.models import DoctorProfile
from .serializers import TherapySerializer, DoctorSerializer, DoctorAvailabilitySerializer, AppointmentSerializer
from accounts.permissions import IsPatient


# List all therapies
class TherapyListView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request):
        therapies = Therapy.objects.all()
        serializer = TherapySerializer(therapies, many=True)
        return Response(serializer.data)

# List all doctors
class DoctorListView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request):
        doctors = DoctorProfile.objects.all()
        serializer = DoctorSerializer(doctors, many=True)
        return Response(serializer.data)

# Doctor availability
class DoctorAvailabilityView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request, doctor_id):
        slots = DoctorAvailability.objects.filter(doctor_id=doctor_id, is_available=True)
        serializer = DoctorAvailabilitySerializer(slots, many=True)
        return Response(serializer.data)

# Book an appointment
class BookAppointmentView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def post(self, request):
        data = request.data.copy()
        serializer = AppointmentSerializer(data=data)
        if serializer.is_valid():
            appointment = serializer.save(patient=request.user)

            # ✅ SMS Notifications (mock mode)
            from .notifications import send_sms_mock, send_email_notification   # import both

            patient_number = request.user.mobile_number
            doctor_number = appointment.doctor.user.mobile_number

            patient_msg = (
                f"Hello {request.user.full_name}, your appointment with "
                f"Dr. {appointment.doctor.user.full_name} on {appointment.date} at "
                f"{appointment.start_time} is confirmed.\n"
                f"Pre-visit: Please arrive 10 minutes early.\n"
                f"Post-visit: Follow the prescribed treatment plan."
            )

            doctor_msg = (
                f"Hello Dr. {appointment.doctor.user.full_name}, you have a new "
                f"appointment with {request.user.full_name} on {appointment.date} "
                f"at {appointment.start_time}."
            )

            # 📩 Print SMS in terminal (mock)
            send_sms_mock(patient_number, patient_msg)
            send_sms_mock(doctor_number, doctor_msg)

            # 📧 Send Email Notifications
            send_email_notification(
                request.user.email,
                "Your Appointment Confirmation",
                patient_msg
            )

            send_email_notification(
                appointment.doctor.user.email,
                "New Appointment Alert",
                doctor_msg
            )

            return Response(
                {"message": "Appointment booked", "appointment_id": appointment.id},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    
# to show appointment details    
    
class AppointmentDetailView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request, pk):
        # Only let the logged-in patient view their own appointment
        appt = get_object_or_404(Appointment, pk=pk, patient=request.user)
        serializer = AppointmentSerializer(appt)
        return Response(serializer.data)
    
# therapy details view
class TherapyDetailView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request, pk):
        therapy = get_object_or_404(Therapy, pk=pk)
        serializer = TherapySerializer(therapy)
        return Response(serializer.data)

# doctor details view
class DoctorDetailView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request, pk):
        doctor = get_object_or_404(DoctorProfile, pk=pk)
        serializer = DoctorSerializer(doctor)
        return Response(serializer.data)
    