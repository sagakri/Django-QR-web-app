from django.contrib import admin
from .models import QRHistory


@admin.register(QRHistory)
class QRHistoryAdmin(admin.ModelAdmin):
    list_display = ('text', 'created_at', 'fg_color', 'bg_color')
    list_filter = ('created_at',)
    search_fields = ('text',)
