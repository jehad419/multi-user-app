from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Company , User
from .serializers import CompanySerializer , UserSerializer
from .permissions import IsAdmin, IsAdminOrManager

class CompanyListCreateView(APIView):
    permission_classes = [IsAdmin]

    def get(self,request):
        companies = Company.objects.all()
        serializer = CompanySerializer(companies,many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer = CompanySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data , status = status.HTTP_201_CREATED)


class UserListCreateView(APIView):
    permission_classes = [IsAdminOrManager]

    def get(self,request):
        if request.user.role == 'manager':
            users = User.objects.filter(company__id=request.user.company.id)
            serializer = UserSerializer(users,many=True)
            return Response(serializer.data)
        users = User.objects.all()
        serializer = UserSerializer(users,many=True)
        return Response(serializer.data)

    def post(self,request):
        if request.user.role == 'manager':
            if not request.data.get('role') == 'staff':
                return Response({
                    "message":"you do not have permission to add manager or admin"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if not request.data.get('company') == request.user.company.id:
                return Response({
                    "message":"you do not have permission to add staff at others company"
                }, status=status.HTTP_400_BAD_REQUEST)
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(company=request.user.company)
        return Response(serializer.data,status=status.HTTP_201_CREATED)