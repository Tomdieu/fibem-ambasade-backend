from django.contrib import admin
from .models import UserProfile, VisaRequest, Appointment, ContactMessage, TimeSlot


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone', 'city')
    list_filter = ('role', 'created_at')
    search_fields = ('user__email', 'user__first_name', 'user__last_name')


@admin.register(VisaRequest)
class VisaRequestAdmin(admin.ModelAdmin):
    list_display = ('reference', 'applicant_name', 'status', 'submitted_at', 'visa_type')
    list_filter = ('status', 'visa_type', 'submitted_at')
    search_fields = ('reference', 'applicant_name', 'email')
    readonly_fields = ('reference', 'submitted_at', 'updated_at')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('confirmation_number', 'first_name', 'service_type', 'appointment_date', 'status')
    list_filter = ('status', 'service_type', 'appointment_date')
    search_fields = ('confirmation_number', 'first_name', 'last_name', 'email')
    readonly_fields = ('confirmation_number', 'created_at', 'updated_at')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'email', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('subject', 'email', 'name')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ('service_type', 'date', 'time', 'available', 'current_appointments', 'max_appointments')
    list_filter = ('service_type', 'date', 'available')
    search_fields = ('date', 'time')
