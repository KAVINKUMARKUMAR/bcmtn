from rest_framework import generics
from .models import TNSTCForm
from .serializers import TNSTCFormSerializer

class TNSTCFormListCreateView(generics.ListCreateAPIView):
    queryset = TNSTCForm.objects.all()
    serializer_class = TNSTCFormSerializer
