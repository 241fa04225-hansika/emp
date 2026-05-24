from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import Employee
from django.views.decorators.csrf import csrf_exempt
import json
@csrf_exempt
def add_employee(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            employee = Employee.objects.create(
                emp_id=data["emp_id"],
                emp_name=data["emp_name"],
                emp_salary=data["emp_salary"],
                emp_email=data["emp_email"]

            )
            return JsonResponse({
                "message": "Employee Added Successfully"
            })
        except Exception as e:
            return JsonResponse({
                "error": str(e)
            })
    return JsonResponse({
        "message": "Invalid Request"
    })