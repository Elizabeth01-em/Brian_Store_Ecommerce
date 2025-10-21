from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, Order, OrderItem

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'image_tag']
    # This will automatically pre-populate the slug field as you type the name
    prepopulated_fields = {'slug': ('name',)}

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />', obj.image.url)
        return "No Image"
    image_tag.short_description = 'Image'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'discount_price', 'stock', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured', 'created_at']
    # This allows you to edit these fields directly from the list view
    list_editable = ['price', 'discount_price', 'stock', 'is_featured']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product'] # A dropdown could be slow with many products
    extra = 0 # Don't show extra empty forms
    readonly_fields = ['price', 'get_cost'] # Add a read-only field for calculated cost

    def get_cost(self, obj):
        return obj.get_cost()
    get_cost.short_description = 'Cost'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'paid', 'created_at']
    list_filter = ['paid', 'created_at']
    search_fields = ['first_name', 'last_name', 'id']
    inlines = [OrderItemInline] # This is the magic line