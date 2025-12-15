from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import ContactForm, OrderCreateForm
from .models import Category, Order, OrderItem, OrderMessage, Product

# Create your views here.


def home(request):
    # --- Contact Form Logic ---
    if request.method == "POST" and "contact_form" in request.POST:
        contact_form = ContactForm(request.POST)
        if contact_form.is_valid():
            name = contact_form.cleaned_data["name"]
            email = contact_form.cleaned_data["email"]
            subject = contact_form.cleaned_data["subject"]
            message = contact_form.cleaned_data["message"]

            # Prepare and send the email
            send_mail(
                f"Message from {name}: {subject}",
                message,
                email,  # From email
                [settings.DEFAULT_FROM_EMAIL],  # To email (set in settings)
            )

            messages.success(
                request, "Thank you! Your message has been sent successfully."
            )
            return redirect("home")  # Redirect to clear the form
    else:
        contact_form = ContactForm()

    # --- Product & Category Fetching Logic (remains the same) ---
    featured_products = Product.objects.filter(is_featured=True)[:8]
    new_arrivals = Product.objects.order_by("-created_at")[:8]
    home_categories = Category.objects.all()[:6]

    context = {
        "featured_products": featured_products,
        "new_arrivals": new_arrivals,
        "home_categories": home_categories,
        "contact_form": contact_form,  # Add form to context
    }
    return render(request, "store/home.html", context)
    featured_products = Product.objects.filter(is_featured=True)[:8]
    new_arrivals = Product.objects.order_by("-created_at")[:8]
    # Fetch categories that you want to display on the homepage, e.g., the first 6
    # You can later add a field like 'is_homepage_category' to the model for more control
    home_categories = Category.objects.all()[:6]

    context = {
        "featured_products": featured_products,
        "new_arrivals": new_arrivals,
        "home_categories": home_categories,
    }
    return render(request, "store/home.html", context)


def product_list(request, category_slug=None):
    # This view will handle both the main shop page and category-filtered pages
    category = None
    categories = Category.objects.all()
    products = Product.objects.all()

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    context = {
        "category": category,
        "categories": categories,
        "products": products,
    }
    return render(request, "store/shop.html", context)


def product_detail(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug)
    # Placeholder for Brian's WhatsApp number. It's better to store this in settings or .env
    brian_whatsapp_number = "+255686576597"  # Use a placeholder number

    context = {
        "product": product,
        "brian_whatsapp_number": brian_whatsapp_number,
    }
    return render(request, "store/product_detail.html", context)


@require_POST
def add_to_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    # For simplicity, we assume quantity is 1. We can add a form for quantity later.
    quantity = int(request.POST.get("quantity", 1))
    cart.add(product=product, quantity=quantity)
    return redirect("cart_detail")  # Redirect to the cart page after adding


def cart_detail(request):
    cart = Cart(request)
    return render(request, "store/cart_detail.html", {"cart": cart})


@require_POST
def remove_from_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect("cart_detail")


@require_POST
def update_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get("quantity"))
    if quantity > 0:
        cart.add(product=product, quantity=quantity, update_quantity=True)
    else:
        # If quantity is 0, remove the item
        cart.remove(product)
    return redirect("cart_detail")


def checkout(request):
    cart = Cart(request)
    if not cart:  # If cart is empty, redirect to shop
        return redirect("product_list")

    if request.method == "POST":
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = (
                form.save()
            )  # Create the Order object but don't save related items yet
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    price=item["price"],
                    quantity=item["quantity"],
                )
                # Decrement product stock
                product = item["product"]
                product.stock -= item["quantity"]
                product.save()

            # Clear the cart
            cart.clear()

            # Redirect to a success page, passing the order ID
            return redirect(reverse("order_success", args=[order.id]))
    else:
        form = OrderCreateForm()

    return render(request, "store/checkout.html", {"cart": cart, "form": form})


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "store/order_success.html", {"order": order})


# search functionality
def search(request):
    query = request.GET.get("q")
    results = []
    if query:
        # Using Q objects to search in multiple fields (name OR description)
        # __icontains makes the search case-insensitive
        results = Product.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query),
        )

    context = {
        "query": query,
        "results": results,
    }
    return render(request, "store/search_results.html", context)


def order_detail(request, order_id):
    """View for customers to see their order details and messages"""
    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST":
        message_text = request.POST.get("message")
        if message_text:
            OrderMessage.objects.create(
                order=order,
                sender_type="customer",
                message=message_text,
            )
            messages.success(request, "Your message has been sent!")
            return redirect("order_detail", order_id=order.id)

    context = {
        "order": order,
        "order_messages": order.messages.all(),
    }
    return render(request, "store/order_detail.html", context)


def my_orders(request):
    """View for customers to see all their orders (by email)"""
    orders = []
    email_query = request.GET.get("email", "")
    
    if email_query:
        orders = Order.objects.filter(email=email_query).order_by("-created_at")
        if not orders:
            messages.warning(request, "No orders found for this email address.")
    
    context = {
        "orders": orders,
        "email_query": email_query,
    }
    return render(request, "store/my_orders.html", context)


def order_tracking(request):
    """Public page to track orders by ID and email"""
    order = None
    error_message = None
    
    if request.method == "POST":
        order_id = request.POST.get("order_id")
        email = request.POST.get("email")
        
        if order_id and email:
            try:
                order = Order.objects.get(id=order_id, email=email)
            except Order.DoesNotExist:
                error_message = "Order not found. Please check your Order ID and email address."
        else:
            error_message = "Please provide both Order ID and email address."
    
    context = {
        "order": order,
        "error_message": error_message,
    }
    return render(request, "store/order_tracking.html", context)

