from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.db.models import Q
from .models import UserProfile, VisaRequest, Appointment, ContactMessage, TimeSlot
from .serializers import (
    UserSerializer, UserProfileSerializer,
    VisaRequestListSerializer, VisaRequestDetailSerializer, VisaRequestCreateUpdateSerializer,
    AppointmentListSerializer, AppointmentDetailSerializer, AppointmentCreateUpdateSerializer,
    ContactMessageListSerializer, ContactMessageDetailSerializer, ContactMessageCreateSerializer,
    TimeSlotSerializer
)


class IsAuthenticatedOrCreateOnly(permissions.BasePermission):
    """Allow unauthenticated users to create, but require authentication otherwise."""
    
    def has_permission(self, request, view):
        if view.action in ['create', 'available_slots']:
            return True
        return request.user and request.user.is_authenticated


class AuthViewSet(viewsets.ViewSet):
    """Handle user authentication, registration, and token management."""
    permission_classes = [permissions.AllowAny]

    @action(detail=False, methods=['post'])
    def register(self, request):
        """Register a new user."""
        email = request.data.get('email')
        password = request.data.get('password')
        first_name = request.data.get('first_name', '')
        last_name = request.data.get('last_name', '')

        if not email or not password:
            return Response(
                {'error': 'Email and password are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(username=email).exists():
            return Response(
                {'error': 'User with this email already exists.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'User registered successfully.',
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'])
    def login(self, request):
        """Login user with email and password."""
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response(
                {'error': 'Email and password are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(username=email)
        except User.DoesNotExist:
            return Response(
                {'error': 'Invalid credentials.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.check_password(password):
            return Response(
                {'error': 'Invalid credentials.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'Login successful.',
            'user': UserSerializer(user).data,
            'profile': UserProfileSerializer(user.profile).data,
            'token': token.key
        }, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def logout(self, request):
        """Logout user by deleting their token."""
        request.user.auth_token.delete()
        return Response(
            {'message': 'Logout successful.'},
            status=status.HTTP_200_OK
        )


class UserProfileViewSet(viewsets.ModelViewSet):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.profile.role == 'admin':
            return UserProfile.objects.all()
        return UserProfile.objects.filter(user=self.request.user)

    def get_object(self):
        if self.request.user.profile.role == 'admin' and self.kwargs.get('pk'):
            return UserProfile.objects.get(pk=self.kwargs['pk'])
        return self.request.user.profile

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile."""
        serializer = self.get_serializer(request.user.profile)
        return Response(serializer.data)

    @action(detail=False, methods=['put', 'patch'])
    def update_profile(self, request):
        """Update current user profile."""
        profile = request.user.profile
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def change_password(self, request):
        """Change current user password."""
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')

        if not old_password or not new_password:
            return Response(
                {'error': 'Old password and new password are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not request.user.check_password(old_password):
            return Response(
                {'error': 'Old password is incorrect.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        request.user.set_password(new_password)
        request.user.save()
        return Response(
            {'message': 'Password changed successfully.'},
            status=status.HTTP_200_OK
        )


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """List users (agents can access to list citizens)."""
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Agents and admins can view all citizen users
        if self.request.user.profile.role in ['agent', 'admin']:
            return User.objects.filter(profile__role='citizen')
        # Citizens can only see themselves
        return User.objects.filter(id=self.request.user.id)


class VisaRequestViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrCreateOnly]

    def get_serializer_class(self):
        if self.action == 'list':
            return VisaRequestListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return VisaRequestCreateUpdateSerializer
        return VisaRequestDetailSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            if user.profile.role == 'admin':
                return VisaRequest.objects.all()
            elif user.profile.role == 'agent':
                return VisaRequest.objects.filter(
                    Q(assigned_agent=user) | Q(status='new')
                )
            else:  # citizen
                return VisaRequest.objects.filter(user=user)
        return VisaRequest.objects.none()

    def perform_create(self, serializer):
        try:
            serializer.save()
        except Exception as e:
            print(f"Error creating visa request: {str(e)}")
            raise

    def create(self, request, *args, **kwargs):
        """Override create to provide better error messages."""
        try:
            return super().create(request, *args, **kwargs)
        except Exception as e:
            print(f"Create exception: {str(e)}")
            raise

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def assign_agent(self, request, pk=None):
        """Assign an agent to a visa request (admin only)."""
        if request.user.profile.role != 'admin':
            return Response(
                {'error': 'Only admins can assign agents.'},
                status=status.HTTP_403_FORBIDDEN
            )

        visa_request = self.get_object()
        agent_id = request.data.get('agent_id')

        try:
            agent = User.objects.get(id=agent_id, profile__role='agent')
            visa_request.assigned_agent = agent
            visa_request.save()
            return Response(
                {'message': 'Agent assigned successfully.'},
                status=status.HTTP_200_OK
            )
        except User.DoesNotExist:
            return Response(
                {'error': 'Agent not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAuthenticated])
    def update_status(self, request, pk=None):
        """Update visa request status."""
        visa_request = self.get_object()
        new_status = request.data.get('status')

        if new_status not in dict(VisaRequest.STATUS_CHOICES):
            return Response(
                {'error': 'Invalid status.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        visa_request.status = new_status
        visa_request.save()
        serializer = self.get_serializer(visa_request)
        return Response(serializer.data)


class AppointmentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrCreateOnly]

    def get_serializer_class(self):
        if self.action == 'list':
            return AppointmentListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return AppointmentCreateUpdateSerializer
        return AppointmentDetailSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            if user.profile.role == 'admin':
                return Appointment.objects.all()
            elif user.profile.role == 'agent':
                return Appointment.objects.filter(
                    Q(assigned_agent=user) | Q(status='scheduled')
                )
            else:  # citizen
                return Appointment.objects.filter(user=user)
        return Appointment.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        if user.profile.role == 'agent':
            # Agent creating appointment: set assigned_agent to the agent, user can be provided in data
            serializer.save(assigned_agent=user)
        else:
            # Citizen creating appointment: set user to the citizen
            serializer.save(user=user)

    @action(detail=False, methods=['get'])
    def available_slots(self, request):
        """Get available appointment slots."""
        service_type = request.query_params.get('service_type')
        date = request.query_params.get('date')

        if not service_type or not date:
            return Response(
                {'error': 'service_type and date are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            slots = TimeSlot.objects.filter(
                service_type=service_type,
                date=date,
                available=True
            )
            serializer = TimeSlotSerializer(slots, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def assign_agent(self, request, pk=None):
        """Assign an agent to an appointment (admin only)."""
        if request.user.profile.role != 'admin':
            return Response(
                {'error': 'Only admins can assign agents.'},
                status=status.HTTP_403_FORBIDDEN
            )

        appointment = self.get_object()
        agent_id = request.data.get('agent_id')

        try:
            agent = User.objects.get(id=agent_id, profile__role='agent')
            appointment.assigned_agent = agent
            appointment.save()
            return Response(
                {'message': 'Agent assigned successfully.'},
                status=status.HTTP_200_OK
            )
        except User.DoesNotExist:
            return Response(
                {'error': 'Agent not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAuthenticated])
    def update_status(self, request, pk=None):
        """Update appointment status."""
        appointment = self.get_object()
        new_status = request.data.get('status')

        if new_status not in dict(Appointment.STATUS_CHOICES):
            return Response(
                {'error': 'Invalid status.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        appointment.status = new_status
        appointment.save()
        serializer = self.get_serializer(appointment)
        return Response(serializer.data)


class ContactMessageViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrCreateOnly]

    def get_serializer_class(self):
        if self.action == 'list':
            return ContactMessageListSerializer
        elif self.action == 'create':
            return ContactMessageCreateSerializer
        return ContactMessageDetailSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            if user.profile.role in ['admin', 'agent']:
                return ContactMessage.objects.all()
        return ContactMessage.objects.none()

    def perform_create(self, serializer):
        serializer.save()

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAuthenticated])
    def mark_as_read(self, request, pk=None):
        """Mark a contact message as read."""
        if request.user.profile.role not in ['admin', 'agent']:
            return Response(
                {'error': 'Only admins and agents can mark messages as read.'},
                status=status.HTTP_403_FORBIDDEN
            )

        contact_message = self.get_object()
        contact_message.status = 'read'
        contact_message.processed_by = request.user
        contact_message.save()
        serializer = self.get_serializer(contact_message)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def reply(self, request, pk=None):
        """Reply to a contact message."""
        if request.user.profile.role not in ['admin', 'agent']:
            return Response(
                {'error': 'Only admins and agents can reply to messages.'},
                status=status.HTTP_403_FORBIDDEN
            )

        contact_message = self.get_object()
        reply_message = request.data.get('reply_message')

        if not reply_message:
            return Response(
                {'error': 'reply_message is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        contact_message.status = 'replied'
        contact_message.reply_message = reply_message
        contact_message.processed_by = request.user
        contact_message.save()
        serializer = self.get_serializer(contact_message)
        return Response(serializer.data)
