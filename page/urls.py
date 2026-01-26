from django.urls import path

from .serializers import BookCreateSerializer
from .views import BookListAPIView, BookRetrieveAPIView, BookCreateAPIView

urlpatterns = [
    path("list/", BookListAPIView.as_view(),name="list"),
    path("create/", BookCreateAPIView.as_view(),name="create"),
    path("retrieve/<int:pk>/", BookRetrieveAPIView.as_view(),name="detail"),
]