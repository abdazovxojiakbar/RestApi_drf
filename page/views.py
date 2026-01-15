from django.shortcuts import render
from rest_framework.generics import ListAPIView
from page.models import Book
from .serializers import BookSerializer


class BookListAPIView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer