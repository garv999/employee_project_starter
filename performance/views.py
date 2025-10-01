from rest_framework import viewsets
from .models import Performance
from .serializers import PerformanceSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class PerformanceViewSet(viewsets.ModelViewSet):
    queryset = Performance.objects.all().order_by('-review_date')
    serializer_class = PerformanceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
