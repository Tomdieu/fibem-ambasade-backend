# FIBEM Ambassade Backend API

A robust **Django REST Framework** backend providing secure, scalable API services for the FIBEM Ambassade Guinea-Bissau application. Built with modern authentication, role-based access control, and comprehensive data management.

## Features

### 🔐 Authentication & Authorization
- **Token-based Authentication** (drf-authtoken)
- **Role-based Access Control** (RBAC)
  - Admin: Full system access
  - Agent: Process applications and manage assignments
  - Citizen: Access own applications and book services
- **Secure Password Hashing** - Django default bcrypt
- **Session Management** - Token expiration and renewal

### 📋 Visa Services
- **Application Management** - Submit, track, and manage visa applications
- **Document Tracking** - Monitor required documents
- **Status Updates** - Real-time status changes
- **Agent Assignment** - Distribute applications to agents
- **Application History** - Full audit trail

### 📅 Appointment System
- **Booking Management** - Create and manage appointments
- **Time Slot Availability** - Check open slots
- **Service Types** - Support multiple services
- **Confirmation Numbers** - Unique booking references
- **Capacity Management** - Control appointment slots

### 📞 Contact Management
- **Message Handling** - Store and manage contact messages
- **Reply System** - Respond to inquiries
- **Status Tracking** - Track message processing

### 👥 User Management
- **User Profiles** - Extended Django user model
- **Profile Data** - Contact information, address, role
- **Role Management** - Assign and manage user roles
- **User Activity** - Track user actions

## Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | Django | 6.0.3 |
| **REST API** | Django REST Framework | 3.17.1 |
| **Authentication** | drf-authtoken | Built-in |
| **Database** | SQLite / PostgreSQL | Latest |
| **CORS** | django-cors-headers | 4.3.1 |
| **Filtering** | django-filter | 25.2 |
| **Python** | Python | 3.8+ |

## Project Structure

```
backend/
├── api/                                    # Main API application
│   ├── migrations/                        # Database migrations
│   │   └── 0001_initial.py
│   ├── management/
│   │   └── commands/
│   │       ├── create_initial_users.py   # Setup initial test users
│   │       └── generate_tokens.py        # Generate auth tokens
│   │
│   ├── models.py                         # Database models (5 models)
│   │   ├── UserProfile                  # Extended user model
│   │   ├── VisaRequest                  # Visa applications
│   │   ├── Appointment                  # Appointment bookings
│   │   ├── ContactMessage               # Contact form messages
│   │   └── TimeSlot                     # Available time slots
│   │
│   ├── serializers.py                   # DRF serializers (12 serializers)
│   │   ├── UserSerializer
│   │   ├── UserProfileSerializer
│   │   ├── VisaRequest[List|Detail|CreateUpdate]Serializer
│   │   ├── Appointment[List|Detail|CreateUpdate]Serializer
│   │   ├── ContactMessage[List|Detail|Create]Serializer
│   │   └── TimeSlotSerializer
│   │
│   ├── views.py                         # API views (5 viewsets)
│   │   ├── AuthViewSet                   # Authentication endpoints
│   │   ├── UserProfileViewSet           # User management
│   │   ├── VisaRequestViewSet           # Visa applications
│   │   ├── AppointmentViewSet           # Appointments
│   │   └── ContactMessageViewSet        # Contact messages
│   │
│   ├── urls.py                          # URL routing
│   ├── admin.py                         # Django admin configuration
│   ├── apps.py                          # App configuration
│   ├── signals.py                       # Django signals
│   └── permissions.py                   # Custom permissions
│
├── backend/                              # Project settings
│   ├── settings.py                      # Django configuration
│   │   ├── Installed apps
│   │   ├── Middleware
│   │   ├── Database config
│   │   ├── REST Framework config
│   │   ├── CORS settings
│   │   └── Authentication settings
│   │
│   ├── urls.py                          # Main URL configuration
│   ├── wsgi.py                          # WSGI application
│   ├── asgi.py                          # ASGI application
│   └── __init__.py
│
├── manage.py                             # Django management script
├── db.sqlite3                            # Development database
├── requirements.txt                      # Python dependencies
├── verify_setup.py                      # Verify installation
├── generate_tokens.py                   # Generate test tokens
│
├── API_DOCUMENTATION.md                 # Comprehensive API docs
└── README.md                             # This file
```

## Quick Start

### Prerequisites
- **Python** 3.8 or higher
- **pip** (Python package manager)
- **virtualenv** (recommended)

### Installation

1. **Navigate to backend**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create database migrations**:
   ```bash
   python manage.py makemigrations api
   ```

5. **Apply migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Create initial users** (optional):
   ```bash
   python manage.py create_initial_users
   ```

7. **Generate auth tokens**:
   ```bash
   python generate_tokens.py
   ```

8. **Run development server**:
   ```bash
   python manage.py runserver
   ```

   Server runs on: **http://localhost:8000**

## Management Commands

```bash
# Create initial test users
python manage.py create_initial_users

# Generate authentication tokens
python generate_tokens.py

# Verify setup
python verify_setup.py

# Create superuser (Django admin)
python manage.py createsuperuser

# Run tests
python manage.py test

# Shell access
python manage.py shell
```

## Test Users

Default test users are created automatically:

| Email | Password | Role | Token |
|-------|----------|------|-------|
| admin@ambassade.gw | admin | Admin | Generated on setup |
| agent@ambassade.gw | agent | Agent | Generated on setup |
| citoyen@test.fr | citoyen | Citizen | Generated on setup |

Use token in `Authorization` header:
```bash
Authorization: Token <your_token_here>
```

## API Endpoints

### Authentication
```
POST   /api/auth/register/        Register new user
POST   /api/auth/login/           Login user (returns token)
POST   /api/auth/logout/          Logout user (requires auth)
```

### User Profile
```
GET    /api/users/profile/me/           Get current user profile
PUT    /api/users/profile/update_profile/  Update profile
```

### Visa Requests
```
GET    /api/visa-requests/                   List visa requests
POST   /api/visa-requests/                   Submit visa request
GET    /api/visa-requests/{id}/              Get request details
PATCH  /api/visa-requests/{id}/update_status/ Update status
POST   /api/visa-requests/{id}/assign_agent/ Assign agent
```

### Appointments
```
GET    /api/appointments/                    List appointments
POST   /api/appointments/                    Book appointment
GET    /api/appointments/{id}/               Get details
GET    /api/appointments/available_slots/    Get available slots
PATCH  /api/appointments/{id}/update_status/ Update status
POST   /api/appointments/{id}/assign_agent/  Assign agent
```

### Contact Messages
```
POST   /api/contact-messages/                Send message
GET    /api/contact-messages/                List messages (admin/agent)
GET    /api/contact-messages/{id}/           Get message details
PATCH  /api/contact-messages/{id}/mark_as_read/ Mark as read
POST   /api/contact-messages/{id}/reply/     Reply to message
```

See [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) for detailed endpoint documentation.

## Database Models

### UserProfile
```python
- user (OneToOneField)      # Django User
- role (CharField)          # admin, agent, citizen
- phone (CharField)         # Contact phone
- address (TextField)       # Street address
- city (CharField)          # City
- postal_code (CharField)   # Postal code
- country (CharField)       # Country
- created_at (DateTimeField)
- updated_at (DateTimeField)
```

### VisaRequest
```python
- reference (CharField)                 # Unique reference number
- first_name, last_name (CharField)    # Applicant name
- birth_date, birth_place (Field)      # Birth info
- nationality (CharField)               # Nationality
- passport_number, passport_expiry      # Passport details
- address_france, postal_code, city     # France address
- email, phone (Field)                  # Contact info
- visa_type (CharField)                 # Type of visa
- departure_date, return_date           # Travel dates
- purpose_of_visit (TextField)          # Purpose
- destination_city (CharField)          # Destination
- inviting_person_* (Field)            # Inviter details
- accommodation_type (CharField)        # Accommodation
- has_passport_scan, has_photo, etc.   # Document tracking
- additional_notes (TextField)          # Extra notes
- status (CharField)                    # Application status
- assigned_agent (ForeignKey)          # Agent handling
- user (ForeignKey)                    # Applicant user
- submitted_at, updated_at (Field)     # Timestamps
```

### Appointment
```python
- confirmation_number (CharField)       # Unique reference
- service_type (CharField)              # Service type
- appointment_date, appointment_time   # Scheduled time
- status (CharField)                    # Status
- first_name, last_name (CharField)    # Attendee name
- email, phone (Field)                  # Contact
- notes (TextField)                     # Special notes
- user (ForeignKey)                    # Associated user (optional)
- assigned_agent (ForeignKey)          # Agent assigned
- created_at, updated_at (Field)       # Timestamps
```

### ContactMessage
```python
- name, email, phone (Field)            # Sender info
- subject (CharField)                   # Subject
- message (TextField)                   # Message content
- status (CharField)                    # Processing status
- reply_message (TextField)             # Reply content
- processed_by (ForeignKey)            # Admin/agent handler
- created_at, updated_at (Field)       # Timestamps
```

### TimeSlot
```python
- service_type (CharField)              # Service type
- date (DateField)                      # Date
- time (TimeField)                      # Time
- available (BooleanField)              # Availability
- max_appointments (IntegerField)       # Capacity
- current_appointments (IntegerField)   # Current bookings
- created_at, updated_at (Field)       # Timestamps
```

## Authentication

### Token-based Authentication
All protected endpoints require token in header:
```bash
Authorization: Token <token_value>
```

### Register
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepass",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepass"
  }'
```

Response:
```json
{
  "message": "Login successful.",
  "user": { "id": 1, "email": "user@example.com", ... },
  "profile": { "role": "citizen", ... },
  "token": "9571f9195ce29a17ebc0536681a2175609e6b239"
}
```

## Permissions & Access Control

### Public Access (No Authentication)
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/appointments/` - Book appointment
- `GET /api/appointments/available_slots/` - Check availability
- `POST /api/contact-messages/` - Send message

### Admin Only
- Manage all visa requests
- View all appointments
- List all contact messages
- Assign agents
- Update application status

### Agent Access
- View assigned visa requests
- View assigned appointments
- View all contact messages
- Update status of assigned items

### Citizen Access
- Submit visa applications
- View own visa requests
- Book appointments
- View own appointments
- Send contact messages

## Configuration

### settings.py - Key Settings

```python
# Debug mode (disable in production)
DEBUG = True

# Allowed hosts
ALLOWED_HOSTS = ['*']  # Restrict in production

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'PAGE_SIZE': 10,
}

# CORS
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:3001",
]
```

## Development Workflow

### 1. Create Model
```python
# models.py
class MyModel(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
```

### 2. Create Migration
```bash
python manage.py makemigrations api
python manage.py migrate
```

### 3. Create Serializer
```python
# serializers.py
class MyModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyModel
        fields = ['id', 'name', 'created_at']
```

### 4. Create ViewSet
```python
# views.py
class MyModelViewSet(viewsets.ModelViewSet):
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer
```

### 5. Register URL
```python
# urls.py
router.register(r'my-models', MyModelViewSet)
```

## Admin Panel

Access Django admin at: **http://localhost:8000/admin**

Login with superuser credentials:
```bash
python manage.py createsuperuser
```

### Available in Admin
- Users
- User Profiles
- Visa Requests
- Appointments
- Contact Messages
- Time Slots

## Testing

### Run Tests
```bash
python manage.py test
python manage.py test api  # Run app tests
python manage.py test api.tests.test_models  # Run specific test
```

### Using Django Shell
```bash
python manage.py shell

# Examples:
from django.contrib.auth.models import User
User.objects.all()

from api.models import VisaRequest
VisaRequest.objects.filter(status='new')
```

## Production Deployment

### Pre-deployment Checklist

1. **Update settings.py**:
   ```python
   DEBUG = False
   SECRET_KEY = 'your-secure-key'
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   ```

2. **Switch to PostgreSQL**:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'fibem_db',
           'USER': 'postgres',
           'PASSWORD': os.getenv('DB_PASSWORD'),
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. **Update CORS**:
   ```python
   CORS_ALLOWED_ORIGINS = [
       'https://yourdomain.com',
       'https://www.yourdomain.com',
   ]
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Collect static files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

6. **Use production WSGI server**:
   ```bash
   # Gunicorn
   pip install gunicorn
   gunicorn backend.wsgi
   ```

### Environment Variables
```bash
DEBUG=False
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:pass@localhost/dbname
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
CORS_ALLOWED_ORIGINS=https://yourdomain.com
```

## Troubleshooting

### Issue: "No such table: api_userprofile"
**Solution**: Run migrations
```bash
python manage.py migrate
```

### Issue: Token not found
**Solution**: Generate tokens
```bash
python generate_tokens.py
```

### Issue: Database locked
**Solution**: Remove old SQLite database and remigrate
```bash
rm db.sqlite3
python manage.py migrate
```

### Issue: CORS errors
Check `CORS_ALLOWED_ORIGINS` in settings.py matches frontend URL

### Issue: Port 8000 in use
```bash
# Find process using port
lsof -i :8000

# Kill process
kill -9 <PID>

# Or use different port
python manage.py runserver 8001
```

## Performance Optimization

### Database Queries
- Use `select_related()` for foreign keys
- Use `prefetch_related()` for reverse relations
- Add database indexes on frequently queried fields

### Caching
- Implement Redis caching for expensive queries
- Cache appointment slots

### Pagination
- Implemented on all list endpoints
- Default: 10 items per page

## Security Best Practices

- ✅ Use HTTPS in production
- ✅ Hash passwords securely
- ✅ Validate all inputs
- ✅ Use environment variables for secrets
- ✅ Enable CORS only for trusted origins
- ✅ Implement rate limiting
- ✅ Regular security updates
- ✅ Monitor error logs

## API Response Format

### Success Response (200-201)
```json
{
  "id": 1,
  "field": "value",
  "created_at": "2024-04-03T10:00:00Z"
}
```

### List Response (Paginated)
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/endpoint/?page=2",
  "previous": null,
  "results": [...]
}
```

### Error Response
```json
{
  "error": "Detailed error message"
}
```

## Support & Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [DRF Token Authentication](https://www.django-rest-framework.org/api-guide/authentication/#tokenauthentication)
- [Frontend README](../frontend/README.md)

## Contributing

### Code Standards
- Follow PEP 8
- Use type hints when possible
- Write docstrings for functions
- Include error handling
- Add tests for new features

### Before Committing
```bash
# No linting tool required, but code should be clean
python manage.py check
python manage.py test
```

## License

This project is proprietary software for FIBEM Ambassade Guinea-Bissau.

## Questions?

Refer to:
1. [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) - Complete API reference
2. [Frontend README](../frontend/README.md) - Frontend documentation
3. [INTEGRATION_DETAIL.md](../INTEGRATION_DETAIL.md) - Frontend-backend integration
