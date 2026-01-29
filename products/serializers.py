from rest_framework import serializers
from .models import Brand, Category, Product

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    
    # Allow writing IDs for brand and category if needed, OR just keep it simple for now. 
    # Since this is primarily for the frontend to DISPLAY, nested serializers are good.
    
    class Meta:
        model = Product
        fields = '__all__'
