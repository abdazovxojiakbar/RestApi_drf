from django.shortcuts import render
from rest_framework.generics import ListAPIView, RetrieveAPIView
from page.models import Book
from .serializers import BookSerializer, BookRetrieveSerializer


class BookListAPIView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


#Retrive(detail)
class BookRetrieveAPIView(RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookRetrieveSerializer