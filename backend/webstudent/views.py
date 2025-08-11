from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg, Min, Max, Count, Q, F
from .models import Semester
from .serializers import SemesterSerializer

class SemesterViewSet(viewsets.ModelViewSet):
    queryset = Semester.objects.all().order_by("id")
    serializer_class = SemesterSerializer

    @action(detail=False, methods=["get"])
    def stats(self, request):
        qs = Semester.objects.values("subject").annotate(
            avg=Avg("score"),
            min=Min("score"),
            max=Max("score"),
            pass_rate=100.0 * Count("id", filter=Q(score__gte=F("max_score") * 0.4)) / Count("id"),
        ).order_by("subject")
        return Response(list(qs))
