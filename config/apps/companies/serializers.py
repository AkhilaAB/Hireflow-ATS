from rest_framework import serializers

from .models import Company


class CompanySerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.email")

    class Meta:
        model = Company
        fields = ["id","name","description","website","email","phone","logo","address","created_by","created_at","updated_at",]
        read_only_fields = ["id","created_by","created_at","updated_at",]

        