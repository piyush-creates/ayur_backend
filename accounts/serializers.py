from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, PatientProfile, DoctorProfile, ChemistProfile

class BaseUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "full_name", "mobile_number", "date_of_birth", "role"]


class PatientRegistrationSerializer(serializers.Serializer):
    # user fields
    full_name = serializers.CharField()
    mobile_number = serializers.CharField()
    email = serializers.EmailField()
    date_of_birth = serializers.DateField(required=False, allow_null=True)
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    # patient-specific
    age = serializers.IntegerField(required=False, allow_null=True)
    gender = serializers.ChoiceField(choices=PatientProfile.GENDER_CHOICES, required=False, allow_null=True)
    medical_history = serializers.CharField(required=False, allow_blank=True, allow_null=True)

    def validate(self, data):
        if data.get("password") != data.get("confirm_password"):
            raise serializers.ValidationError({"password": "Passwords do not match."})
        validate_password(data.get("password"))
        return data

    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("confirm_password", None)

        # Pop patient fields
        age = validated_data.pop("age", None)
        gender = validated_data.pop("gender", None)
        medical_history = validated_data.pop("medical_history", "")

        user = User.objects.create_user(
            email=validated_data["email"],
            full_name=validated_data["full_name"],
            mobile_number=validated_data["mobile_number"],
            password=password,
            role="PATIENT",
            date_of_birth=validated_data.get("date_of_birth"),
        )

        PatientProfile.objects.create(
            user=user,
            age=age,
            gender=gender,
            medical_history=medical_history,
        )
        return user


class DoctorRegistrationSerializer(serializers.Serializer):
    full_name = serializers.CharField()
    mobile_number = serializers.CharField()
    email = serializers.EmailField()
    date_of_birth = serializers.DateField(required=False, allow_null=True)
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    clinic_hospital_name = serializers.CharField()
    license_number = serializers.CharField()
    specialization = serializers.CharField()
    degree = serializers.CharField()
    degree_document = serializers.FileField(required=False, allow_null=True)

    name_of_nic = serializers.CharField()
    nic_number = serializers.CharField()
    address_on_nic = serializers.CharField()
    postal_code = serializers.CharField()
    nic_document = serializers.FileField(required=False, allow_null=True)

    def validate(self, data):
        if data.get("password") != data.get("confirm_password"):
            raise serializers.ValidationError({"password": "Passwords do not match."})
        validate_password(data.get("password"))
        return data

    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("confirm_password", None)

        clinic_hospital_name = validated_data.pop("clinic_hospital_name", "")
        license_number = validated_data.pop("license_number", "")
        specialization = validated_data.pop("specialization", "")
        degree = validated_data.pop("degree", "")
        degree_document = validated_data.pop("degree_document", None)

        name_of_nic = validated_data.pop("name_of_nic", "")
        nic_number = validated_data.pop("nic_number", "")
        address_on_nic = validated_data.pop("address_on_nic", "")
        postal_code = validated_data.pop("postal_code", "")
        nic_document = validated_data.pop("nic_document", None)

        user = User.objects.create_user(
            email=validated_data["email"],
            full_name=validated_data["full_name"],
            mobile_number=validated_data["mobile_number"],
            password=password,
            role="DOCTOR",
            date_of_birth=validated_data.get("date_of_birth"),
        )

        DoctorProfile.objects.create(
            user=user,
            clinic_hospital_name=clinic_hospital_name,
            license_number=license_number,
            specialization=specialization,
            degree=degree,
            degree_document=degree_document,
            name_of_nic=name_of_nic,
            nic_number=nic_number,
            address_on_nic=address_on_nic,
            postal_code=postal_code,
            nic_document=nic_document,
        )
        return user


class ChemistRegistrationSerializer(serializers.Serializer):
    full_name = serializers.CharField()
    mobile_number = serializers.CharField()
    email = serializers.EmailField()
    date_of_birth = serializers.DateField(required=False, allow_null=True)
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    pharmacy_name = serializers.CharField()
    drug_license_number = serializers.CharField()
    gst_number = serializers.CharField()
    license_image = serializers.FileField(required=False, allow_null=True)

    def validate(self, data):
        if data.get("password") != data.get("confirm_password"):
            raise serializers.ValidationError({"password": "Passwords do not match."})
        validate_password(data.get("password"))
        return data

    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("confirm_password", None)

        pharmacy_name = validated_data.pop("pharmacy_name", "")
        drug_license_number = validated_data.pop("drug_license_number", "")
        gst_number = validated_data.pop("gst_number", "")
        license_image = validated_data.pop("license_image", None)

        user = User.objects.create_user(
            email=validated_data["email"],
            full_name=validated_data["full_name"],
            mobile_number=validated_data["mobile_number"],
            password=password,
            role="CHEMIST",
            date_of_birth=validated_data.get("date_of_birth"),
        )

        ChemistProfile.objects.create(
            user=user,
            pharmacy_name=pharmacy_name,
            drug_license_number=drug_license_number,
            gst_number=gst_number,
            license_image=license_image,
        )
        return user
