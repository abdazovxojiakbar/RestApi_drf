from django.contrib import admin
from django.core.paginator import Page

from .models import Book

# Register your models here.

admin.site.register(Book)