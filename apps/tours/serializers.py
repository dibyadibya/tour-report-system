from rest_framework import serializers
from .models import Officer, Tour


class OfficerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Officer
        fields = "__all__"


class TourSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tour
        fields = "__all__"