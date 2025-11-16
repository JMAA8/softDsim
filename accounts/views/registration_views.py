from rest_framework import generics

from accounts.serializers.registration_serializers import RegistrationSerializer

class RegistrationView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer