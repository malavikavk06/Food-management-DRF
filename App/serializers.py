from rest_framework import serializers
from App.models import OrderModel,Category
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','password']
        read_only_fields=['id']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"
        read_only_fields=['id','name','']

class OrderSerializer(serializers.ModelSerializer):
    owner=serializers.StringRelatedField(read_only=True)
    class Meta:
        model=OrderModel
        fields="__all__"
        read_only_fields=['id','owner','order_date']

    # def validate_quantity(self,value):
    #     if self.quantity==0:
    #         raise serializers.ValidationError("quantity must be greater than 0")
    #     return value

