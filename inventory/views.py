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


class CategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        categories = Category.objects.filter(company=request.user.company)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(company=request.user.company)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CategoryDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, request):
        try:
            return Category.objects.get(pk=pk, company = request.user.company)
        except Category.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self.get_object(pk, request)
        if not obj:
            return Response({"error":"Categoyr Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(obj)
        return Response(serializer.data)

    def put(self, request, pk):
        obj = self.get_object(pk, request)
        if not obj:
            return Response({"error":"Category Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(obj, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(company=request.user.company)
        return Response(serializer.data)

    def patch(self, request, pk):
        obj = self.get_object(pk, request)
        if not obj:
            return Response({"message":"Category Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(obj, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(company=request.user.company)
        return Response(serializer.data)

    def delete(self, request, pk):
        obj = self.get_object(pk, request)
        if not obj:
            return Response({"message":"Category Not Found"},status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response({"message":"Deleted Successfully"},status=status.HTTP_200_OK)

class ProductListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        products = Product.objects.filter(company = request.user.company)
        category = request.query_params.get('category')
        search = request.query_params.get('search')
        if category:
            products = products.filter(category_id=category)
        if search:
            products = products.filter(name__icontains=search)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(company=request.user.company)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ProductDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_objects(self, pk, request):
        try:
            return Product.objects.get(pk=pk, company=request.user.company)
        except Product.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"message":"Product Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(obj)
        return Response(serializer.data)

    def put(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"message":"Product Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(obj, data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

    def patch(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"message":"Product Not Found"},status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(obj, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

    def delete(self, request, pk):
        obj = self.get_objects(pk, request)
        if not obj:
            return Response({"message":"Product Not Found"}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response({"message":"Deleted Successfully"}, status=status.HTTP_200_OK)