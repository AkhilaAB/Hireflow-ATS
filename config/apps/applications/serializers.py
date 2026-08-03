from rest_framework import serializers
from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    candidate_email = serializers.ReadOnlyField(source="candidate.email")
    job_title = serializers.ReadOnlyField(source="job.title")

    class Meta:
        model = Application
        fields = [
            "id",
            "job",
            "job_title",
            "candidate",
            "candidate_email",
            "resume",
            "cover_letter",
            "status",
            "recruiter_notes",
            "applied_at",
        ]

        read_only_fields = [
            "candidate",
            "status",
            "recruiter_notes",
        ]