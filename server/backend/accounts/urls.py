from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('login/', views.login_user, name='login_user'),
    path('dashboard/', views.dashboard_stats, name='dashboard_stats'),

    path('jobs/', views.client_jobs, name='client_jobs'),
    path('jobs/create/', views.create_job, name='create_job'),

    path('messages/', views.client_messages, name='client_messages'),
    path('payments/', views.client_payments, name='client_payments'),

    path('',views.home, name='home'),
]


