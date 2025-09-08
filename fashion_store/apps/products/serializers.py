from rest_framework import serializers
from .models import Product, Category

class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at', 'product_count']
    
    def get_product_count(self, obj):
        return obj.products.filter(is_active=True).count()

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    discount_price = serializers.SerializerMethodField()
    is_featured = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'category', 'category_name',
            'is_active', 'created_at', 'discount_price', 'is_featured'
        ]
    
    def get_discount_price(self, obj):
        # Simple discount calculation - you can enhance this
        return float(obj.price * 0.85)  # 15% discount
    
    def get_is_featured(self, obj):
        # Simple featured logic - first 8 products
        return obj.id <= 8