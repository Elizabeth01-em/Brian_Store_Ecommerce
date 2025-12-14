from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Order, OrderItem, OrderMessage, Product

# Register your models here.


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "image_tag"]
    fields = ["name", "slug", "image"]  # Explicitly show these fields in the form
    # This will automatically pre-populate the slug field as you type the name
    prepopulated_fields = {"slug": ("name",)}

    def image_tag(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />',
                obj.image.url,
            )
        return "No Image"

    image_tag.short_description = "Image"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "category",
        "price",
        "discount_price",
        "stock",
        "is_featured",
        "created_at",
    ]
    list_filter = ["category", "is_featured", "created_at"]
    # This allows you to edit these fields directly from the list view
    list_editable = ["price", "discount_price", "stock", "is_featured"]
    search_fields = ["name", "description"]
    prepopulated_fields = {"slug": ("name",)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ["product"]  # A dropdown could be slow with many products
    extra = 0  # Don't show extra empty forms
    readonly_fields = ["price", "get_cost"]  # Add a read-only field for calculated cost

    def get_cost(self, obj):
        return obj.get_cost()

    get_cost.short_description = "Cost"


class OrderMessageInline(admin.TabularInline):
    model = OrderMessage
    extra = 1
    fields = ["message", "sender_type", "created_at"]
    readonly_fields = ["created_at"]
    can_delete = False

    def get_queryset(self, request):
        # Only show messages that were created, hide the form display in some cases
        qs = super().get_queryset(request)
        return qs


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "first_name",
        "last_name",
        "email",
        "phone",
        "status",
        "paid",
        "created_at",
    ]
    list_filter = ["status", "paid", "created_at"]
    search_fields = ["first_name", "last_name", "id", "email"]
    list_editable = ["status"]
    readonly_fields = ["id", "created_at", "get_total", "customer_details"]
    inlines = [OrderItemInline, OrderMessageInline]
    ordering = ["id"]
    fieldsets = (
        (
            "Order Information",
            {
                "fields": ("id", "created_at", "status", "paid", "get_total"),
            },
        ),
        (
            "Customer Details",
            {
                "fields": (
                    "customer_details",
                    "first_name",
                    "last_name",
                    "email",
                    "phone",
                ),
            },
        ),
        (
            "Shipping Address",
            {
                "fields": ("address", "city"),
            },
        ),
    )

    def get_total(self, obj):
        return f"${obj.get_total_cost()}"

    get_total.short_description = "Total Cost"

    def customer_details(self, obj):
        return format_html(
            "<strong>Name:</strong> {} {}<br><strong>Email:</strong> {}<br><strong>Phone:</strong> {}",
            obj.first_name,
            obj.last_name,
            obj.email,
            obj.phone,
        )

    customer_details.short_description = "Customer"


class OrderMessageAdmin(admin.ModelAdmin):
    list_display = ["id", "order", "sender_type", "created_at", "message_preview"]
    list_filter = ["sender_type", "created_at"]
    search_fields = ["order__id", "message"]
    readonly_fields = ["order", "created_at"]

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def message_preview(self, obj):
        return obj.message[:100] + "..." if len(obj.message) > 100 else obj.message

    message_preview.short_description = "Message"
