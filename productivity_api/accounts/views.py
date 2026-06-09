from django.contrib.auth.models import User
from django.shortcuts import render
from rest_framework import status,viewsets 
from rest_framework.permissions import AllowAny
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

# Create your views here.
class AuthViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]
    
    @action(detail=False,methods=['post'])
    def register(self,request):
        username=  request.data.get("username")
        email = request.data.get("email", "")
        password = request.data.get('password')
        
        if not username or not password:
            return Response({
                "details":"username and password are required"
            },status=status.HTTP_400_BAD_REQUEST)
            
        if User.objects.filter(username=username).exists():
            return Response(
                {"detail":"Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
        )
        user = User.objects.create_user(username=username,email=email,password=password)
        refresh = RefreshToken.for_user(user)
        # token, created = Token.objects.get_or_create(user=user)
        
        return Response({
            "id":user.id,
            "username":user.username,
            "email":user.email,
            "access":str(refresh.access_token),
            "refresh":str(refresh)
        },status=status.HTTP_201_CREATED)
        
    @action(detail=False,methods=["post"])
    def login(self,request):
        username = request.data.get("username")
        password = request.data.get('password')
        
        if not username or not password:
            return Response({
                "details":"Username and password are required"
            },status=status.HTTP_400_BAD_REQUEST)
            
        user = authenticate(username=username,password=password)
        if user is None:
            return Response(    {"detail": "Invalid username or password."},status=status.HTTP_400_BAD_REQUEST)
        
            
        # token, created = Token.objects.get_or_create(user=user)
        refresh = RefreshToken.for_user(user)
        
        return Response({
            "id":user.id,
            "username":user.username,
            "email":user.email,
            "access":str(refresh.access_token),
            "refresh":str(refresh)
        })