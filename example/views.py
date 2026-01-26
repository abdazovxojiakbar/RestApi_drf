from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.generics import CreateAPIView, DestroyAPIView, ListAPIView, UpdateAPIView, RetrieveAPIView, \
    get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Products

from .models import Products
from .serializers import ProductsCreateSerializer, ProductsListSerializer, ProductsRetrieveSerializer, ProductsUpdateSerializer, ProductsDestroySerializer


class ProductsCreateAPIView(CreateAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsCreateSerializer

class ProductsListAPIView(ListAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsListSerializer

class ProductsRetrieveAPIView(RetrieveAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsRetrieveSerializer

class ProductsUpdateAPIView(UpdateAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsUpdateSerializer

class ProductsDestroyAPIView(DestroyAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsDestroySerializer

# 📌 LIST va CREATE (GET, POST)
@api_view(['GET', 'POST'])
def product_list_create_view(request):
    if request.method == 'GET':
        products = Products.objects.all()
        serializer = ProductsListSerializer(products, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ProductsCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 📌 RETRIEVE, UPDATE, DELETE (GET, PUT, PATCH, DELETE)
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail_view(request, pk):
    product = get_object_or_404(Products, pk=pk)

    if request.method == 'GET':
        serializer = ProductsRetrieveSerializer(product)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = ProductsUpdateSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PATCH':
        serializer = ProductsUpdateSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        product.delete()
        return Response({"message": "Mahsulot o‘chirildi."}, status=status.HTTP_204_NO_CONTENT)