from django.contrib import admin
from .models import Collect, Payment

@admin.register(Collect)
class CollectAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'occasion', 'target_amount', 'current_amount', 'end_datetime', 'is_active']
    list_filter = ['occasion', 'created_at', 'end_datetime']
    search_fields = ['title', 'description', 'author__username']
    readonly_fields = ['current_amount', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['user', 'collect', 'amount', 'is_paid', 'created_at']
    list_filter = ['is_paid', 'created_at']
    search_fields = ['user__username', 'collect__title']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'