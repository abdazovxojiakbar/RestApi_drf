from django.urls import path
<<<<<<< HEAD

from .serializers import BookCreateSerializer
from .views import BookListAPIView, BookRetrieveAPIView, BookCreateAPIView
=======
from .views import BookListAPIView, BookRetrieveAPIView, BookCreateAPIView, ProductListAPIView, ProductCreateAPIView, ProductRetrieveAPIView, ProductUpdateAPIView, ProductDestroyAPIView
>>>>>>> 08e66a7b49026302e68b2b3567a522a739e9e8c5

urlpatterns = [
    path("list/", BookListAPIView.as_view(),name="list"),
    path("create/", BookCreateAPIView.as_view(),name="create"),
    path("retrieve/<int:pk>/", BookRetrieveAPIView.as_view(),name="detail"),

    #Products
    path("product/create/", ProductCreateAPIView.as_view(), name="product-create"),
    path("product/list/", ProductListAPIView.as_view(), name="product-list"),
    path("product/retrieve/<int:pk>/", ProductRetrieveAPIView.as_view(), name="product-detail"),
    path("product/update/<int:pk>/", ProductUpdateAPIView.as_view(), name="product-update"),
    path("product/destroy/<int:pk>/", ProductDestroyAPIView.as_view(), name="product-destroy"),
]