from django.urls import path

from . import views

urlpatterns = [
    # Home Page
    path("", views.home, name="home"),
    # Shop Page (shows all products)
    path("shop/", views.product_list, name="product_list"),
    # Shop Page filtered by category
    path(
        "shop/<slug:category_slug>/",
        views.product_list,
        name="product_list_by_category",
    ),
    # Product Detail Page
    path("product/<slug:product_slug>/", views.product_detail, name="product_detail"),
    # Cart URLs
    path("cart/", views.cart_detail, name="cart_detail"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path(
        "cart/remove/<int:product_id>/",
        views.remove_from_cart,
        name="remove_from_cart",
    ),
    path("cart/update/<int:product_id>/", views.update_cart, name="update_cart"),
    # Checkout URLs
    path("checkout/", views.checkout, name="checkout"),
    path("order/success/<int:order_id>/", views.order_success, name="order_success"),
    path("order/<int:order_id>/", views.order_detail, name="order_detail"),
    path("my-orders/", views.my_orders, name="my_orders"),
    path("track-order/", views.order_tracking, name="order_tracking"),
    # Search URL
    path("search/", views.search, name="search"),
]
