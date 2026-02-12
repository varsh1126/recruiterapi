from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

import json

@csrf_exempt
def login_user(request):
    if request.method == "POST":
        data = json.loads(request.body)

        role = data.get("role")      # recruiter / freelancer
        email = data.get("email")
        password = data.get("password")

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=400)

        user = authenticate(username=user_obj.username, password=password)

        if user is not None:
            return JsonResponse({
                "message": "Login successful",
                "role": role,
                "username": user.username,
                "email": user.email
            })
        else:
            return JsonResponse({"error": "Invalid password"}, status=400)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    return Response({"message": "Welcome to dashboard!"})
