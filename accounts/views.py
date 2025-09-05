from django.shortcuts import render
from rest_framework import generics,permissions
from django.contrib.auth import get_user_model
from .serializers import *
# Create your views here.

User = get_user_model()


# Register a new user
class Registerview(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

# View/Update logged-in user Profile

class Profileview(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
    
    

