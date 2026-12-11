from django.contrib import admin
from django.urls import path
from shop.views import home_view, login_view, logout_view, manager_orders_view


from shop.views import (
    home_view, login_view, logout_view, manager_orders_view,
    product_detail_view, add_to_cart, cart_view, checkout_view, order_detail_view
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('manager_orders/', manager_orders_view, name='manager_orders'),
    path('product/<int:pk>/', product_detail_view, name='product_detail'),
    path('cart/add/<int:si_id>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart_view, name='cart'),
    path('checkout/', checkout_view, name='checkout'),
path('manager_orders/<int:pk>/', order_detail_view, name='order_detail'),
]