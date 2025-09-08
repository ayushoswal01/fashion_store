from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # Product endpoints
    path('', views.ProductListView.as_view(), name='product_list'),
    path('<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('featured/', views.FeaturedProductsView.as_view(), name='featured_products'),
    path('search/', views.ProductSearchView.as_view(), name='product_search'),
    
    # Admin endpoints
    path('admin/create/', views.ProductCreateView.as_view(), name='admin_create_product'),
    path('admin/<int:pk>/update/', views.ProductUpdateView.as_view(), name='admin_update_product'),
    path('admin/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='admin_delete_product'),
]