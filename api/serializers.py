from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, VisaRequest, Appointment, ContactMessage, TimeSlot


class UserSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'profile']
        read_only_fields = ['id']

    def get_profile(self, obj):
        if hasattr(obj, 'profile'):
            return {'role': obj.profile.role}
        return None


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'role', 'phone', 'address', 'city', 'postal_code', 'country', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class VisaRequestListSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisaRequest
        fields = ['id', 'reference', 'applicant_name', 'status', 'visa_type', 'submitted_at', 'email']
        read_only_fields = ['id', 'reference', 'submitted_at']


class VisaRequestDetailSerializer(serializers.ModelSerializer):
    assigned_agent_name = serializers.SerializerMethodField()

    class Meta:
        model = VisaRequest
        fields = [
            'id', 'reference', 'first_name', 'last_name', 'applicant_name',
            'birth_date', 'birth_place', 'nationality', 'passport_number',
            'passport_expiry', 'address_france', 'postal_code', 'city',
            'email', 'phone', 'visa_type', 'departure_date', 'return_date',
            'purpose_of_visit', 'destination_city', 'inviting_person_name',
            'inviting_person_address', 'accommodation_type',
            'has_passport_scan', 'has_photo', 'has_invitation_letter',
            'has_proof_accommodation', 'has_proof_funds', 'additional_notes',
            'status', 'assigned_agent_name', 'submitted_at', 'updated_at'
        ]
        read_only_fields = ['id', 'reference', 'submitted_at', 'updated_at']

    def get_assigned_agent_name(self, obj):
        if obj.assigned_agent:
            return f"{obj.assigned_agent.first_name} {obj.assigned_agent.last_name}"
        return None


class VisaRequestCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisaRequest
        fields = [
            'reference', 'first_name', 'last_name', 'birth_date', 'birth_place', 'nationality',
            'passport_number', 'passport_expiry', 'address_france', 'postal_code',
            'city', 'email', 'phone', 'visa_type', 'departure_date', 'return_date',
            'purpose_of_visit', 'destination_city', 'inviting_person_name',
            'inviting_person_address', 'accommodation_type',
            'has_passport_scan', 'has_photo', 'has_invitation_letter',
            'has_proof_accommodation', 'has_proof_funds', 'additional_notes'
        ]
        read_only_fields = ['reference']

    def validate_visa_type(self, value):
        """Validate visa type is from allowed choices."""
        valid_choices = [choice[0] for choice in VisaRequest.VISA_TYPE_CHOICES]
        if value not in valid_choices:
            raise serializers.ValidationError(
                f"Invalid visa type. Must be one of: {', '.join(valid_choices)}"
            )
        return value

    def validate_birth_date(self, value):
        """Ensure birth date is in the past."""
        from django.utils import timezone
        if value >= timezone.now().date():
            raise serializers.ValidationError("Birth date must be in the past.")
        return value

    def validate(self, data):
        """Additional validation for date relationships."""
        if data.get('departure_date') and data.get('return_date'):
            if data['return_date'] <= data['departure_date']:
                raise serializers.ValidationError(
                    "Return date must be after departure date."
                )
        return data

    def create(self, validated_data):
        user = self.context['request'].user
        applicant_name = f"{validated_data.get('first_name')} {validated_data.get('last_name')}"
        reference = 'REF-' + str(abs(hash(applicant_name + str(__import__('time').time()))))[-8:]
        
        visa_request = VisaRequest.objects.create(
            user=user,
            applicant_name=applicant_name,
            reference=reference,
            **validated_data
        )
        return visa_request


class AppointmentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'confirmation_number', 'service_type', 'appointment_date', 'appointment_time', 'status', 'email']
        read_only_fields = ['id', 'confirmation_number']


class AppointmentDetailSerializer(serializers.ModelSerializer):
    assigned_agent_name = serializers.SerializerMethodField()

    class Meta:
        model = Appointment
        fields = [
            'id', 'confirmation_number', 'service_type', 'appointment_date',
            'appointment_time', 'status', 'first_name', 'last_name', 'email',
            'phone', 'notes', 'assigned_agent_name', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'confirmation_number', 'created_at', 'updated_at']

    def get_assigned_agent_name(self, obj):
        if obj.assigned_agent:
            return f"{obj.assigned_agent.first_name} {obj.assigned_agent.last_name}"
        return None


class AppointmentCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = [
            'service_type', 'appointment_date', 'appointment_time',
            'first_name', 'last_name', 'email', 'phone', 'notes'
        ]

    def create(self, validated_data):
        user = self.context['request'].user if self.context['request'].user.is_authenticated else None
        confirmation_number = 'RDV-' + str(abs(hash(f"{validated_data['first_name']}{validated_data['last_name']}{__import__('time').time()}")))[-6:]
        
        appointment = Appointment.objects.create(
            user=user,
            confirmation_number=confirmation_number,
            **validated_data
        )
        return appointment


class ContactMessageListSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'subject', 'email', 'status', 'created_at']
        read_only_fields = ['id', 'created_at']


class ContactMessageDetailSerializer(serializers.ModelSerializer):
    processed_by_name = serializers.SerializerMethodField()

    class Meta:
        model = ContactMessage
        fields = [
            'id', 'name', 'email', 'phone', 'subject', 'message', 'status',
            'reply_message', 'processed_by_name', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_processed_by_name(self, obj):
        if obj.processed_by:
            return f"{obj.processed_by.first_name} {obj.processed_by.last_name}"
        return None


class ContactMessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']

    def create(self, validated_data):
        contact_message = ContactMessage.objects.create(**validated_data)
        return contact_message


class TimeSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = ['id', 'service_type', 'date', 'time', 'available', 'max_appointments', 'current_appointments']
        read_only_fields = ['id']
