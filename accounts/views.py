from django.shortcuts import render
from rest_framework import generics
from .serializers import RegisterSerializer
from .models import User
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response


# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class CookieTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        # response.data contains 'access' & 'refresh'
        refresh = response.data.get('refresh')
        access = response.data.get('access')
        if refresh:
            # set refresh token in HttpOnly cookie
            response.set_cookie(
                key='refresh_token',
                value=refresh,
                httponly=True,
                secure=not settings.DEBUG,   # True in prod
                samesite='Lax',
                max_age=7*24*60*60
            )
            # Optional: remove refresh from response body so frontend can't read it
            del response.data['refresh']
        return response
