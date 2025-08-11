from django.contrib import admin
from django.urls import path
from orders import views
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/place-order/')),
    path('', views.home, name='home'),  # NEW: Homepage
    path('admin/', admin.site.urls),
    path('place-order/', views.place_order, name='place_order'),
    path('order-success/', views.order_success, name='order_success'),
    path('contact/', views.contact, name='contact'),
    path('contact-success/', views.contact_success, name='contact_success'),
]