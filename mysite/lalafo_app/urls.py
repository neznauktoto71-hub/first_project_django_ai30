from urllib.parse import urlsplit
from django.conf.urls.i18n import urlpatterns
from django.urls import path
from .views import CategoryListViewSet, ProductViewSet, ProductDetailViewset, ProductCreateViewSet



urlpatterns = [
    path('category/', CategoryListViewSet.as_view(), name='category-list'),
    path('product/', ProductViewSet.as_view(), name='product-list'),
    path('product/<int:pk>/', ProductDetailViewset.as_view(),name='product-detail'),
    path('product_create/', ProductCreateViewSet.as_view(), name='product-create')
]