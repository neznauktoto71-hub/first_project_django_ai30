from django.forms import ModelForm
from .models import Product

class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'product_name', 'product_image',
                  'price', 'description', 'owner', 'phone_number']