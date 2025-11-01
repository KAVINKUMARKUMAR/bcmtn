from django.urls import path
from .views import TNSTCFormListCreateView

urlpatterns = [
    path('inputform/', TNSTCFormListCreateView.as_view(), name='inputform-list-create'),
]
