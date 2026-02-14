
from django.views.generic import ListView, DetailView, CreateView
from .models import Category, Product
from .forms import ProductForm
from django.urls import reverse_lazy

class CategoryListViewSet(ListView):
    queryset = Category. objects.all()
    context_object_name = 'category'
    template_name = 'category_list.html'

class ProductViewSet(ListView):
    queryset = Product.objects.all()
    context_object_name = 'products'
    template_name = 'product_list.html'

class ProductDetailViewset(DetailView):
    queryset = Product.objects.all()
    context_object_name = 'product_detail'
    template_name = 'product_detail.html'

class ProductCreateViewSet(CreateView):
    form_class = ProductForm
    template_name = 'product_create.html'
    success_url = reverse_lazy('product-list')

