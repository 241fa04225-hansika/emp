from django.urls import path
from .views import add_employee

urlpatterns = [

    path('add_emp/', add_employee),

]