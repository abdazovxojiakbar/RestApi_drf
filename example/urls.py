from .views import ProductsCreateAPIView, ProductsListAPIView, ProductsRetrieveAPIView, ProductsUpdateAPIView, \
    ProductsDestroyAPIView, product_detail_view, product_list_create_view
from django.urls import path

urlpatterns = [
    # Products Add
    path("products/create/", ProductsCreateAPIView.as_view(),name="products-create"),
    path("products/list/", ProductsListAPIView.as_view(),name="products-list"),
    path("products/retrieve/<int:pk>/", ProductsRetrieveAPIView.as_view(),name="products-retrieve"),
    path("products/update/<int:pk>/", ProductsUpdateAPIView.as_view(),name="products-update"),
    path("products/destroy/<int:pk>/", ProductsDestroyAPIView.as_view(),name="products-destroy"),

    # Orders

    path("test/<int:pk>/", product_detail_view),
    path("test/", product_list_create_view),
]