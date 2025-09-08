from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# Main URL patterns
urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Homepage
    path('', TemplateView.as_view(template_name='index.html'), name='home'),

    # API endpoints
    path('api/auth/', include('apps.authentication.urls')),
    path('api/products/', include('apps.products.urls')),
    path('api/cart/', include('apps.cart.urls')),
    path('api/orders/', include('apps.orders.urls')),

    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # Frontend pages  
    path('products/', TemplateView.as_view(template_name='products/product_list.html'), name='products'),
    path('cart/', TemplateView.as_view(template_name='cart/cart.html'), name='cart'),
    path('login/', TemplateView.as_view(template_name='authentication/login.html'), name='login'),
    path('signup/', TemplateView.as_view(template_name='authentication/signup.html'), name='signup'),
    path('profile/', TemplateView.as_view(template_name='authentication/profile.html'), name='profile'),
    path('orders/', TemplateView.as_view(template_name='orders/order_history.html'), name='orders'),
    path('checkout/', TemplateView.as_view(template_name='cart/checkout.html'), name='checkout'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = "Fashion Store Administration"
admin.site.site_title = "Fashion Store Admin"
admin.site.index_title = "Welcome to Fashion Store Administration"