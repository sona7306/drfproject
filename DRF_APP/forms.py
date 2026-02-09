from rest_framework import serializers

from DRF_APP.models import student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = student
        fields = ["name", "age", "roll_no", "department"]
