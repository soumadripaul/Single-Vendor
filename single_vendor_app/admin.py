from django.contrib import admin

from .models import Banner, CartItem, Coupon, Order, OrderItem, PaymentTransaction, Product, UserProfile


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'order', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'subtitle')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'is_featured', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description', 'category')
    list_filter = ('is_featured', 'category')


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ('code', 'get_discount_display', 'is_active', 'usage_count', 'max_usage', 'expiry_date', 'created_at')
    list_filter = ('is_active', 'discount_type', 'expiry_date')
    search_fields = ('code', 'description')
    readonly_fields = ('usage_count', 'created_at', 'updated_at')

    def get_discount_display(self, obj):
        if obj.discount_type == 'percentage':
            return f"{obj.discount_value}%"
        else:
            return f"৳{obj.discount_value}"
    get_discount_display.short_description = 'Discount'


class OrderItemInline(admin.TabularInline):
	model = OrderItem
	extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'user', 'status', 'payment_status', 'subtotal', 'discount_amount', 'total_amount', 'created_at')
	list_filter = ('status', 'payment_status')
	inlines = [OrderItemInline]
	readonly_fields = ('subtotal', 'discount_amount', 'total_amount', 'created_at', 'updated_at')


@admin.register(PaymentTransaction)
class PaymentTransactionAdmin(admin.ModelAdmin):
	list_display = ('transaction_id', 'order', 'amount', 'status', 'gateway', 'created_at')
	list_filter = ('status', 'gateway')


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
	list_display = ('product', 'user', 'session_key', 'quantity', 'added_at')

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'city', 'email_verified', 'created_at')
    list_filter = ('email_verified', 'country')
    search_fields = ('user__username', 'user__email', 'phone')