
from django.db import models
from django.contrib.auth.models import User

class Job(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    budget = models.FloatField()
    status = models.CharField(max_length=50, default="Active")
    created_at = models.DateTimeField(auto_now_add=True)

class Proposal(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE)
    bid_amount = models.FloatField()
    status = models.CharField(max_length=50, default="Pending")

class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name="received_messages", on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

class Payment(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    amount = models.FloatField()
    status = models.CharField(max_length=50, default="Completed")
    paid_at = models.DateTimeField(auto_now_add=True)
