from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AuthViewSet, UserProfileViewSet, UserViewSet,
    VisaRequestViewSet, AppointmentViewSet,
    ContactMessageViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'users/profile', UserProfileViewSet, basename='user-profile')
router.register(r'visa-requests', VisaRequestViewSet, basename='visa-request')
router.register(r'appointments', AppointmentViewSet, basename='appointment')
router.register(r'contact-messages', ContactMessageViewSet, basename='contact-message')

auth_patterns = [
    path('register/', AuthViewSet.as_view({'post': 'register'}), name='auth-register'),
    path('login/', AuthViewSet.as_view({'post': 'login'}), name='auth-login'),
    path('logout/', AuthViewSet.as_view({'post': 'logout'}), name='auth-logout'),
]

urlpatterns = [
    path('auth/', include(auth_patterns)),
    path('', include(router.urls)),
]
