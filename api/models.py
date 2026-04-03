from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('agent', 'Agent'),
        ('citizen', 'Citizen'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='citizen')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} ({self.role})"

    class Meta:
        verbose_name_plural = "User Profiles"


class VisaRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('archived', 'Archived'),
        ('missing', 'Missing Documents'),
    ]

    VISA_TYPE_CHOICES = [
        ('short_stay', 'Short Stay'),
        ('long_stay', 'Long Stay'),
        ('treatment', 'Medical Treatment'),
        ('business', 'Business'),
        ('transit', 'Transit'),
    ]

    reference = models.CharField(max_length=50, unique=True)
    applicant_name = models.CharField(max_length=255)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    birth_place = models.CharField(max_length=255)
    nationality = models.CharField(max_length=100)
    passport_number = models.CharField(max_length=50)
    passport_expiry = models.DateField()
    address_france = models.TextField()
    postal_code = models.CharField(max_length=10)
    city = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    
    visa_type = models.CharField(max_length=50, choices=VISA_TYPE_CHOICES)
    departure_date = models.DateField()
    return_date = models.DateField()
    purpose_of_visit = models.TextField()
    destination_city = models.CharField(max_length=100)
    inviting_person_name = models.CharField(max_length=255, blank=True, null=True)
    inviting_person_address = models.TextField(blank=True, null=True)
    accommodation_type = models.CharField(max_length=100)
    
    has_passport_scan = models.BooleanField(default=False)
    has_photo = models.BooleanField(default=False)
    has_invitation_letter = models.BooleanField(default=False)
    has_proof_accommodation = models.BooleanField(default=False)
    has_proof_funds = models.BooleanField(default=False)
    additional_notes = models.TextField(blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    assigned_agent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_visas')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='visa_requests')
    
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.reference} - {self.applicant_name}"

    class Meta:
        ordering = ['-submitted_at']


class Appointment(models.Model):
    SERVICE_TYPE_CHOICES = [
        ('visa', 'Visa'),
        ('passeport', 'Passport'),
        ('legalisation', 'Legalization'),
        ('inscription', 'Registration'),
        ('rendezvous', 'General Appointment'),
    ]

    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]

    confirmation_number = models.CharField(max_length=50, unique=True)
    service_type = models.CharField(max_length=50, choices=SERVICE_TYPE_CHOICES)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    notes = models.TextField(blank=True, null=True)
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments', null=True, blank=True)
    assigned_agent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_appointments')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.confirmation_number} - {self.first_name} {self.last_name}"

    class Meta:
        ordering = ['appointment_date', 'appointment_time']


class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('archived', 'Archived'),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    
    reply_message = models.TextField(blank=True, null=True)
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='processed_messages')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.subject} - {self.email}"

    class Meta:
        ordering = ['-created_at']


class TimeSlot(models.Model):
    service_type = models.CharField(max_length=50, choices=[
        ('visa', 'Visa'),
        ('passeport', 'Passport'),
        ('legalisation', 'Legalization'),
        ('inscription', 'Registration'),
        ('rendezvous', 'General Appointment'),
    ])
    date = models.DateField()
    time = models.TimeField()
    available = models.BooleanField(default=True)
    max_appointments = models.IntegerField(default=1)
    current_appointments = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.service_type} - {self.date} {self.time}"

    class Meta:
        ordering = ['date', 'time']
        unique_together = ['service_type', 'date', 'time']
