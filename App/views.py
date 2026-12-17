from django.shortcuts import render
from django.contrib.auth.models import User
from App.models import Category,OrderModel
from App.serializers import UserSerializer,CategorySerializer,OrderSerializer
from rest_framework.generics import CreateAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import authentication,permissions

# Create your views here.

class UserRegisterView(CreateAPIView):
    serializer_class=UserSerializer

    def perform_create(self, serializer):
        return User.objects.create_user(**serializer.validated_data)

class CategoryCreateView(CreateAPIView):
    serializer_class=CategorySerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

class OrderCreateListView(ListCreateAPIView):
    serializer_class=OrderSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        return OrderModel.objects.filter(owner=self.request.user)

class OrderRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):
    serializer_class=OrderSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    queryset=OrderModel.objects.all()
    lookup_url_kwarg="id"
