from django.contrib import admin
from .models import Checklist, ChecklistItem
@admin.register(Checklist)
class ChecklistAdmin(admin.ModelAdmin):
    list_display = ('flight_number','date','filed_by','created_at')
@admin.register(ChecklistItem)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('check_text','checklist','status','sequence')
