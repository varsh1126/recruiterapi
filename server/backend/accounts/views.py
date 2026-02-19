from django.contrib.auth import authenticate
from django.http import HttpResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.db.models import Sum
from .models import Job, Proposal, Message, Payment
from .serializers import *


# 🔐 LOGIN API (Token Based)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            "message": "Login successful",
            "token": token.key
        })

    return Response({"error": "Invalid Credentials"}, status=400)


# 📊 Dashboard Welcome
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    return Response({
        "message": f"Welcome {request.user.username}!"
    })


# 📊 Dashboard Stats
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    user = request.user

    active_projects = Job.objects.filter(client=user, status="Active").count()
    pending_proposals = Proposal.objects.filter(job__client=user, status="Pending").count()
    total_spent = Payment.objects.filter(job__client=user).aggregate(
        Sum('amount')
    )['amount__sum'] or 0
    hired_freelancers = Proposal.objects.filter(
        job__client=user,
        status="Accepted"
    ).values('freelancer').distinct().count()

    return Response({
        "active_projects": active_projects,
        "pending_proposals": pending_proposals,
        "total_spent": total_spent,
        "hired_freelancers": hired_freelancers
    })


# 📁 Get Client Jobs
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def client_jobs(request):
    jobs = Job.objects.filter(client=request.user)
    serializer = JobSerializer(jobs, many=True)
    return Response(serializer.data)


# ➕ Create Job
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_job(request):
    serializer = JobSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(client=request.user)
        return Response(serializer.data)

    return Response(serializer.errors, status=400)


# 💬 Recent Messages
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def client_messages(request):
    messages = Message.objects.filter(
        receiver=request.user
    ).order_by('-timestamp')[:5]

    serializer = MessageSerializer(messages, many=True)
    return Response(serializer.data)


# 💰 Payments
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def client_payments(request):
    payments = Payment.objects.filter(
        job__client=request.user
    )

    serializer = PaymentSerializer(payments, many=True)
    return Response(serializer.data)


# Home API
def home(request):
    return HttpResponse("Welcome to the Freelance Platform API!")

