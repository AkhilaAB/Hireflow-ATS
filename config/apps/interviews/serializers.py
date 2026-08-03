from rest_framework import serializers

from .models import Interview


class InterviewSerializer(serializers.ModelSerializer):

    candidate = serializers.ReadOnlyField(source="application.candidate.email")
    job = serializers.ReadOnlyField(source="application.job.title")
    class Meta:
        model = Interview
        fields = [
            "id",
            "application",
            "candidate",
            "job",
            "interviewer",
            "interview_date",
            "interview_time",
            "meeting_link",
            "feedback",
            "rating",
            "status",
            "created_at",
        ]

        read_only_fields = [
            "created_at",
        ]