from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.companies.models import Company
from apps.jobs.models import Job
from apps.applications.models import Application
from apps.interviews.models import Interview


class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        data = {
            "total_companies": Company.objects.count(),
            "total_jobs": Job.objects.count(),
            "open_jobs": Job.objects.filter(status="OPEN").count(),
            "closed_jobs": Job.objects.filter(status="CLOSED").count(),
            "total_candidates": Application.objects.values(
                "candidate"
            ).distinct().count(),
            "total_applications": Application.objects.count(),
            "scheduled_interviews": Interview.objects.filter(
                status="SCHEDULED"
            ).count(),
            "hired_candidates": Application.objects.filter(
                status="HIRED"
            ).count(),
        }

        return Response(data)
