from django.urls import path
from .views import BookListAPIView, BookRetrieveAPIView

urlpatterns = [
    path("list/", BookListAPIView.as_view(),name="list"),
    path("retrieve/<int:pk>/", BookRetrieveAPIView.as_view(),name="detail"),
]