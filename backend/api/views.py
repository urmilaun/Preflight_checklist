from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Checklist, ChecklistItem
from .serializers import ChecklistSerializer, ChecklistItemSerializer

class ChecklistViewSet(viewsets.ModelViewSet):
    queryset = Checklist.objects.all().order_by('-created_at')
    serializer_class = ChecklistSerializer

    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        data = request.data.copy()
        data['checklist'] = pk
        serializer = ChecklistItemSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class ChecklistItemViewSet(viewsets.ModelViewSet):
    queryset = ChecklistItem.objects.all().order_by('sequence')
    serializer_class = ChecklistItemSerializer
