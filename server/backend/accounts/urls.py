from django.urls import path
from .views import login_user
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import dashboard

urlpatterns = [
    
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('dashboard/', dashboard, name='dashboard')
   ]

""""
path("login/", login_user, name="login_user"),
"""

