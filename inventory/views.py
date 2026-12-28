from email import message
from functools import partial
from gc import get_objects

from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from .models import Customer, Category, Product
from .serializers import CustomerSerializer, CategorySerializer, ProductSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class CustomerListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        customers = Customer.objects.filter(company=request.user.company)
        search = request.query_params.get('search')
        if search:
            customers = customers.filter(name__icontains=search)
        serializer = CustomerSerializer(customers,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer=  CustomerSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(company=request.user.company)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomerDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_objects(self,pk, request):
        try:
            return Customer.objects.get(pk=pk, company = request.user.company)
        except Customer.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"error":"Customer Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CustomerSerializer(obj)
        return Response(serializer.data)

    def put(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"error":"Customer Not Found"},status=status.HTTP_404_NOT_FOUND)
        serializer = CustomerSerializer(obj, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"message":"Customer Not Found"},status=status.HTTP_404_NOT_FOUND)
        serializer = CustomerSerializer(obj, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"message":"Customer Not Found"},status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response({"message":"Deleted Successfully"})
