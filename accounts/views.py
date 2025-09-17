from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework.permissions import IsAuthenticated
from .permissions import IsPatient, IsDoctor, IsChemist

from .serializers import (
    PatientRegistrationSerializer,
    DoctorRegistrationSerializer,
    ChemistRegistrationSerializer,
)
from .models import User

# ---------- Registration endpoints (same as Chunk 1) ----------
class RegisterPatientView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = PatientRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"detail": "Patient account created successfully.", "user_id": user.id}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RegisterDoctorView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = DoctorRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"detail": "Doctor account created successfully.", "user_id": user.id}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RegisterChemistView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = ChemistRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"detail": "Chemist account created successfully.", "user_id": user.id}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------- LOGIN endpoint (email + password) ----------
class LoginView(APIView):
    """
    POST with JSON: { "email": "...", "password": "..." }
    Returns: { refresh, access, role, user_id, email, full_name }
    """
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response({"detail": "Email and password are required."}, status=status.HTTP_400_BAD_REQUEST)

        # Use Django's authenticate. Pass username=email because our USERNAME_FIELD is 'email'
        user = authenticate(request, username=email, password=password)
        if user is None:
            return Response({"detail": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)
        if not user.is_active:
            return Response({"detail": "Account disabled."}, status=status.HTTP_403_FORBIDDEN)

        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)
        refresh_token = str(refresh)

        return Response(
            {
                "refresh": refresh_token,
                "access": access_token,
                "role": user.role,
                "user_id": user.id,
                "email": user.email,
                "full_name": user.full_name,
            },
            status=status.HTTP_200_OK,
        )


# ---------- Profile endpoint (protected) ----------
class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user
        data = {
            "user_id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "mobile_number": user.mobile_number,
            "date_of_birth": user.date_of_birth,
            "role": user.role,
        }

        # Attach role-specific profile fields if present
        try:
            if user.role == "PATIENT" and hasattr(user, "patient_profile"):
                p = user.patient_profile
                data["profile"] = {
                    "age": p.age,
                    "gender": p.gender,
                    "medical_history": p.medical_history,
                }
            elif user.role == "DOCTOR" and hasattr(user, "doctor_profile"):
                d = user.doctor_profile
                # build file URLs safely
                def file_url(field):
                    try:
                        if field and hasattr(field, "url"):
                            return request.build_absolute_uri(field.url)
                    except:
                        return None
                    return None

                data["profile"] = {
                    "clinic_hospital_name": d.clinic_hospital_name,
                    "license_number": d.license_number,
                    "specialization": d.specialization,
                    "degree": d.degree,
                    "degree_document_url": file_url(d.degree_document),
                    "name_of_nic": d.name_of_nic,
                    "nic_number": d.nic_number,
                    "address_on_nic": d.address_on_nic,
                    "postal_code": d.postal_code,
                    "nic_document_url": file_url(d.nic_document),
                }
            elif user.role == "CHEMIST" and hasattr(user, "chemist_profile"):
                c = user.chemist_profile
                def file_url(field):
                    try:
                        if field and hasattr(field, "url"):
                            return request.build_absolute_uri(field.url)
                    except:
                        return None
                    return None

                data["profile"] = {
                    "pharmacy_name": c.pharmacy_name,
                    "drug_license_number": c.drug_license_number,
                    "gst_number": c.gst_number,
                    "license_image_url": file_url(c.license_image),
                }
        except Exception:
            # in case profile relations are missing, just continue
            pass

        return Response(data, status=status.HTTP_200_OK)
    
# ---------- Patient Dashboard ----------
class PatientDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsPatient]

    def get(self, request, *args, **kwargs):
        return Response(
            {"message": f"Welcome {request.user.full_name}, this is the Patient Dashboard!"},
            status=status.HTTP_200_OK
        )

# ---------- Doctor Dashboard ----------
class DoctorDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsDoctor]

    def get(self, request, *args, **kwargs):
        return Response(
            {"message": f"Welcome Dr. {request.user.full_name}, this is the Doctor Dashboard!"},
            status=status.HTTP_200_OK
        )

# ---------- Chemist Dashboard ----------
class ChemistDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsChemist]

    def get(self, request, *args, **kwargs):
        return Response(
            {"message": f"Welcome {request.user.full_name}, this is the Chemist Dashboard!"},
            status=status.HTTP_200_OK
        )    
