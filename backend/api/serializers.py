from rest_framework import serializers
from .models import Checklist, ChecklistItem

class ChecklistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistItem
        fields = ['id','checklist','check_text','status','comment','sequence','created_at','updated_at']

class ChecklistSerializer(serializers.ModelSerializer):
    items = ChecklistItemSerializer(many=True, read_only=True)
    class Meta:
        model = Checklist
        fields = ['id','flight_number','date','filed_by','filing_time','departure_location','departure_time','arrival_location','est_arrival_time','created_at','updated_at','items']
