# FIBEM Ambassade Backend API Documentation

## Overview

This document provides a comprehensive guide for the Django REST Framework backend API for the FIBEM Ambassade Guinea-Bissau application. The API is built with Django 6.0.3 and uses Token-based authentication via `drf-authtoken`.

## Technology Stack

- **Framework**: Django 6.0.3
- **REST API**: Django REST Framework 3.17.1
- **Authentication**: Token Authentication (drf-authtoken)
- **Database**: SQLite (development), can be switched to PostgreSQL for production
- **CORS**: django-cors-headers for cross-origin requests

## Project Structure

```
backend/
├── api/
│   ├── migrations/          # Database migrations
│   ├── management/
│   │   └── commands/        # Custom management commands
│   ├── models.py            # Data models
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API views/viewsets
│   ├── urls.py              # URL routing
│   ├── admin.py             # Admin interface configuration
│   ├── apps.py              # App configuration
│   └── signals.py           # Django signals
├── backend/
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI application
│   └── asgi.py              # ASGI application
├── manage.py
└── requirements.txt
```

## API Endpoints

### Authentication Endpoints

#### Register User
- **POST** `/api/auth/register/`
- **Body**:
```json
{
  "email": "user@example.com",
  "password": "securepassword",
  "first_name": "John",
  "last_name": "Doe"
}
```
- **Response**: User object + auth token

#### Login
- **POST** `/api/auth/login/`
- **Body**:
```json
{
  "email": "user@example.com",
  "password": "securepassword"
}
```
- **Response**: User object + auth token + profile data

#### Logout
- **POST** `/api/auth/logout/`
- **Headers**: `Authorization: Token <token>`
- **Response**: Success message

### User Profile Endpoints

#### Get Current User Profile
- **GET** `/api/users/profile/me/`
- **Headers**: `Authorization: Token <token>`

#### Update User Profile
- **PUT/PATCH** `/api/users/profile/update_profile/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "phone": "+33123456789",
  "address": "123 Rue de Paris",
  "city": "Paris",
  "postal_code": "75001",
  "country": "France"
}
```

### Visa Request Endpoints

#### List Visa Requests
- **GET** `/api/visa-requests/`
- **Headers**: `Authorization: Token <token>`
- **Query Parameters**:
  - `page`: Page number for pagination

#### Get Visa Request Details
- **GET** `/api/visa-requests/{id}/`
- **Headers**: `Authorization: Token <token>`

#### Submit Visa Request
- **POST** `/api/visa-requests/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "birth_date": "1990-01-15",
  "birth_place": "Lisbon",
  "nationality": "Portuguese",
  "passport_number": "AB123456",
  "passport_expiry": "2030-12-31",
  "address_france": "123 Rue de Paris, 75001 Paris",
  "postal_code": "75001",
  "city": "Paris",
  "email": "john@example.com",
  "phone": "+33123456789",
  "visa_type": "short_stay",
  "departure_date": "2024-05-15",
  "return_date": "2024-06-15",
  "purpose_of_visit": "Tourism",
  "destination_city": "Bissau",
  "inviting_person_name": "Jane Doe",
  "inviting_person_address": "456 Avenida Principal, Bissau",
  "accommodation_type": "Hotel",
  "has_passport_scan": true,
  "has_photo": true,
  "has_invitation_letter": false,
  "has_proof_accommodation": true,
  "has_proof_funds": true,
  "additional_notes": "Tourism visit"
}
```

#### Update Visa Request Status
- **PATCH** `/api/visa-requests/{id}/update_status/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "status": "approved"
}
```
- **Status Options**: `new`, `pending`, `approved`, `rejected`, `archived`, `missing`

#### Assign Agent to Visa Request (Admin only)
- **POST** `/api/visa-requests/{id}/assign_agent/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "agent_id": 2
}
```

### Appointment Endpoints

#### List Appointments
- **GET** `/api/appointments/`
- **Headers**: `Authorization: Token <token>` (optional)

#### Get Appointment Details
- **GET** `/api/appointments/{id}/`
- **Headers**: `Authorization: Token <token>` (optional)

#### Get Available Time Slots
- **GET** `/api/appointments/available_slots/`
- **Query Parameters**:
  - `service_type`: Service type (required) - `visa`, `passeport`, `legalisation`, `inscription`, `rendezvous`
  - `date`: Date in YYYY-MM-DD format (required)

Example:
```
GET /api/appointments/available_slots/?service_type=visa&date=2024-05-20
```

#### Book Appointment
- **POST** `/api/appointments/`
- **Headers**: `Authorization: Token <token>` (optional)
- **Body**:
```json
{
  "service_type": "visa",
  "appointment_date": "2024-05-20",
  "appointment_time": "10:30",
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone": "+33123456789",
  "notes": "Please confirm appointment 24 hours before"
}
```

#### Update Appointment Status
- **PATCH** `/api/appointments/{id}/update_status/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "status": "completed"
}
```
- **Status Options**: `scheduled`, `completed`, `cancelled`, `no_show`

#### Assign Agent to Appointment (Admin only)
- **POST** `/api/appointments/{id}/assign_agent/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "agent_id": 2
}
```

### Contact Message Endpoints

#### List Contact Messages (Admin/Agent only)
- **GET** `/api/contact-messages/`
- **Headers**: `Authorization: Token <token>`

#### Get Contact Message Details (Admin/Agent only)
- **GET** `/api/contact-messages/{id}/`
- **Headers**: `Authorization: Token <token>`

#### Send Contact Message
- **POST** `/api/contact-messages/`
- **Body**:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+33123456789",
  "subject": "Visa Application Help",
  "message": "I need help with my visa application process."
}
```

#### Mark Contact Message as Read (Admin/Agent only)
- **PATCH** `/api/contact-messages/{id}/mark_as_read/`
- **Headers**: `Authorization: Token <token>`

#### Reply to Contact Message (Admin/Agent only)
- **POST** `/api/contact-messages/{id}/reply/`
- **Headers**: `Authorization: Token <token>`
- **Body**:
```json
{
  "reply_message": "Thank you for contacting us. We will process your request shortly."
}
```

## Authentication

The API uses Token-based authentication. To authenticate requests:

1. Register a new user or login with existing credentials
2. Receive an authentication token in the response
3. Include the token in the `Authorization` header for all protected endpoints:
   ```
   Authorization: Token <your_token_here>
   ```

### Default Test Users

The following users are created by default (password = username):

| Email | Password | Role |
|-------|----------|------|
| admin@ambassade.gw | admin | Admin |
| agent@ambassade.gw | agent | Agent |
| citoyen@test.fr | citoyen | Citizen |

## User Roles

### Admin
- Full access to all endpoints
- Can view and manage all visa requests, appointments, and contact messages
- Can assign agents to requests and appointments
- Can manage time slots

### Agent
- Can view new/pending visa requests and appointments
- Can view contact messages
- Can update request/appointment status
- Can be assigned to handle specific requests

### Citizen
- Can view only their own visa requests and appointments
- Can submit new visa requests and book appointments
- Can send contact messages

## Setup & Installation

### Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### Installation Steps

1. **Create Virtual Environment**:
   ```bash
   cd backend
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Create Database Migrations**:
   ```bash
   python manage.py makemigrations api
   ```

4. **Apply Migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create Initial Users** (optional):
   ```bash
   python manage.py create_initial_users
   ```

6. **Create Superuser** (for Django admin):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run Development Server**:
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/api/`

## Usage Examples

### Register and Login

```bash
# Register
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepass",
    "first_name": "John",
    "last_name": "Doe"
  }'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepass"
  }'
```

### Submit Visa Request

```bash
curl -X POST http://localhost:8000/api/visa-requests/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    ...
  }'
```

### Book Appointment

```bash
curl -X POST http://localhost:8000/api/appointments/ \
  -H "Content-Type: application/json" \
  -d '{
    "service_type": "visa",
    "appointment_date": "2024-05-20",
    "appointment_time": "10:30",
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone": "+33123456789"
  }'
```

## Frontend Integration

The frontend uses an API client (`lib/api-client.ts`) to communicate with this backend. The client automatically:

- Manages authentication tokens
- Handles requests/responses
- Manages redirects on 401 errors
- Provides error handling

### Configuration

Set the API URL in the frontend `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

## Database Models

### UserProfile
- Extends Django User model
- Stores user role (admin, agent, citizen)
- Stores additional contact information

### VisaRequest
- Tracks visa application status
- Stores applicant information
- Tracks document submission
- Can be assigned to agents

### Appointment
- Tracks appointment bookings
- Stores appointment time and service type
- Can be assigned to agents

### ContactMessage
- Stores contact form submissions
- Tracks message status and replies
- Can be processed by admin/agents

### TimeSlot
- Stores available appointment time slots
- Tracks capacity management

## Error Handling

All API endpoints return standard HTTP status codes:

- **200**: Success
- **201**: Created
- **400**: Bad Request
- **401**: Unauthorized
- **403**: Forbidden
- **404**: Not Found
- **500**: Server Error

Error responses include a message:
```json
{
  "error": "Error description"
}
```

## CORS Configuration

The API is configured to accept requests from:
- `http://localhost:3000`
- `http://localhost:3001`
- `http://127.0.0.1:3000`
- `http://127.0.0.1:3001`

Update `CORS_ALLOWED_ORIGINS` in `settings.py` for production.

## Production Deployment

### Important Settings to Update

1. **settings.py**:
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   SECRET_KEY = 'generate-a-new-secure-key'
   ```

2. Use PostgreSQL instead of SQLite:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'fibem_db',
           'USER': 'postgres',
           'PASSWORD': 'password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. Update CORS allowed origins for production domains

4. Use HTTPS

## Troubleshooting

### Import Errors
If you encounter import errors, ensure the virtual environment is activated and all dependencies are installed.

### Database Errors
If migrations fail, delete `db.sqlite3` and `api/migrations/` except `__init__.py`, then run migrations again.

### CORS Errors
If you see CORS errors, check that your frontend URL is in `CORS_ALLOWED_ORIGINS` in `settings.py`.

### Token Authentication Failed
Ensure you're including the token in the `Authorization` header as `Token <token>` (with the space).

## Support

For issues or questions, refer to:
- Django Documentation: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- DRF Token Auth: https://www.django-rest-framework.org/api-guide/authentication/#tokenauthentication
