from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import Interview
from .serializers import InterviewSerializer
from apps.common.services.email_service import EmailService

class InterviewViewSet(ModelViewSet):
    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]

    queryset = Interview.objects.select_related(
        "application",
        "application__candidate",
        "application__job",
    )

    def get_queryset(self):
        user = self.request.user

        if user.role == "ADMIN":
            return self.queryset

        if user.role == "RECRUITER":
            return self.queryset.filter(
                application__job__company__created_by=user
            )

        return self.queryset.filter(
            application__candidate=user
        )



    def perform_create(self, serializer):

        interview = serializer.save(interviewer=self.request.user)

        EmailService.send_html_email(
            subject="Interview Scheduled",
            template_name="emails/interview_scheduled.html",
            context={
                "candidate_name": interview.application.candidate.first_name,
                "company": interview.application.job.company.name,
                "job_title": interview.application.job.title,
                "interview_date": interview.interview_date,
                "interview_time": interview.interview_time,
                "meeting_link": interview.meeting_link,
            },
            recipients=[
                interview.application.candidate.email
            ],
        )
