from django.db import models
import uuid

class Checklist(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    flight_number = models.CharField(max_length=128)
    date = models.DateField(null=True, blank=True)
    filed_by = models.CharField(max_length=128, blank=True)
    filing_time = models.TimeField(null=True, blank=True)
    departure_location = models.CharField(max_length=128, blank=True)
    departure_time = models.TimeField(null=True, blank=True)
    arrival_location = models.CharField(max_length=128, blank=True)
    est_arrival_time = models.TimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.flight_number} - {self.date}"

class ChecklistItem(models.Model):
    STATUS_CHOICES = [('Pending','Pending'),('Completed','Completed'),('Not Required','Not Required')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checklist = models.ForeignKey(Checklist, related_name='items', on_delete=models.CASCADE)
    check_text = models.CharField(max_length=512)
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='Pending')
    comment = models.CharField(max_length=512, blank=True)
    sequence = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['sequence','created_at']
