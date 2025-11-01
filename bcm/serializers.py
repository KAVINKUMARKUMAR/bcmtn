from rest_framework import serializers
from .models import TNSTCForm

class TNSTCFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = TNSTCForm
        fields = '__all__'
