from functools import partial

from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Company , User
from .serializers import CompanySerializer , UserSerializer
from .permissions import IsAdmin, IsAdminOrManager
from django.db.models import Q
from django.shortcuts import get_object_or_404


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
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)



class CompanyDetilView(APIView):
    permission_classes = [IsAdminOrManager]

    def get_object(self,pk):
        try:
            return Company.objects.get(pk=pk)
        except Company.DoesNotExist:
            return None

    def get(self, request, pk):
        if request.user.role == "manager":
            user = request.user
            if not user.company.id == pk:
                return Response({"message":"You do not have permission so see others company"},status=status.HTTP_400_BAD_REQUEST)
        company = self.get_object(pk)
        if not company:
            return Response(
                {"error":"Company Not found"},
                status=status.HTTP_404_NOT_FOUND)
        serializer = CompanySerializer(company)
        return Response(serializer.data)

    def put(self, request, pk):
        if request.user.role == "manager":
            user = request.user
            if not user.company.id == pk:
                return Response(
                    {"message":"You do not have permission to manipulate others company"},
                    status=status.HTTP_400_BAD_REQUEST)

        company = self.get_object(pk)
        if not company:
            return Response({"error":"Company Not Found"},status=status.HTTP_404_NOT_FOUND)
        serializer = CompanySerializer(company, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        if request.user.role == "manager":
            user = request.user
            if not user.company.id == pk:
                return Response(
                    {"message":"You do not have permission to manipulate others company"},
                    status=status.HTTP_400_BAD_REQUEST)

        company = self.get_object(pk)
        if not company:
            return Response({"error":"Company Not Found"},status=status.HTTP_404_NOT_FOUND)
        serializer = CompanySerializer(company, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        if request.user.role == "manager":
            user = request.user
            if not user.company.id == pk:
                return Response(
                        {"message":"You do not have permission to manipulate others company"},
                        status=status.HTTP_400_BAD_REQUEST)
        
        company = self.get_object(pk)
        if not company:
            return Response({"error":"Company Not Found"},status=status.HTTP_404_NOT_FOUND)
        company.delete()
        return Response({
            "message":"Company Deleted Successfully"
        }, status=status.HTTP_200_OK)


class UserDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, request, pk):
        user = request.user
        if user.role == 'admin':
            queryset = User.objects.all()
        elif user.role == 'manager':
            queryset = User.objects.filter(
                Q(id=user.id) |
                Q(company=user.company, role='staff')
            )
        elif user.role == 'staff':
            queryset = User.objects.filter(id=user.id)
        else:
            queryset = User.objects.none()
        return get_object_or_404(queryset,pk=pk)
        

    def get(self, request , pk):
        user = self.get_object(request, pk)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        user = self.get_object(request, pk)
        serializer = UserSerializer(user , data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        user = self.get_object(request, pk)
        serializer = UserSerializer(user , data = request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        user = self.get_object(request, pk)
        user.delete()
        return Response({"message":"Deleted Successfully"})
    
