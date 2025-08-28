
from django.urls import path
from expense.views import TransactionAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    # auth endpoints
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('transaction/', TransactionAPIView.as_view()),           # GET all, POST
    # GET one, PUT, DELETE
    path('transaction/<int:pk>/', TransactionAPIView.as_view()),


]
