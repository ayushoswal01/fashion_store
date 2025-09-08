from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer

class ProductListView(generics.ListCreateAPIView):
    """List all products or create a new product"""
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        category = self.request.query_params.get('category', None)
        search = self.request.query_params.get('search', None)
        featured = self.request.query_params.get('featured', None)
        
        if category:
            queryset = queryset.filter(category__name__icontains=category)
        if search:
            queryset = queryset.filter(name__icontains=search)
        if featured:
            # For now, just return first 8 products as featured
            queryset = queryset[:8]
            
        return queryset.order_by('-created_at')

class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a product"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

class CategoryListView(generics.ListAPIView):
    """List all categories with product count"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]

class FeaturedProductsView(generics.ListAPIView):
    """Get featured products"""
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        return Product.objects.filter(is_active=True)[:8]

class ProductSearchView(generics.ListAPIView):
    """Search products"""
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        query = self.request.query_params.get('q', '')
        if query:
            return Product.objects.filter(
                name__icontains=query,
                is_active=True
            )
        return Product.objects.none()

# Admin views for product management
class ProductCreateView(generics.CreateAPIView):
    """Create a new product (admin only)"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, permissions.IsAdminUser]

class ProductUpdateView(generics.UpdateAPIView):
    """Update a product (admin only)"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, permissions.IsAdminUser]

class ProductDeleteView(generics.DestroyAPIView):
    """Delete a product (admin only)"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, permissions.IsAdminUser]

# Additional API endpoints
@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def product_count(request):
    """Get total product count"""
    count = Product.objects.filter(is_active=True).count()
    return Response({'count': count})

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def category_products(request, category_name):
    """Get products by category"""
    try:
        category = Category.objects.get(name__iexact=category_name)
        products = Product.objects.filter(category=category, is_active=True)
        serializer = ProductSerializer(products, many=True)
        return Response({
            'category': category.name,
            'products': serializer.data,
            'count': products.count()
        })
    except Category.DoesNotExist:
        return Response({'error': 'Category not found'}, status=404)