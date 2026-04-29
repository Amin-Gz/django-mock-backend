from django.shortcuts import render
from rest_framework import viewsets
from .models import User
from .serializers import users_serializers


class users_viewset(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = users_serializers
