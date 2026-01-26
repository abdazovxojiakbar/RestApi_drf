from rest_framework import serializers
from rest_framework.generics import ListAPIView
from .models import Book
from django.shortcuts import render

class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=300)
    description = serializers.CharField()
    price = serializers.IntegerField()

class BookRetrieveSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=300)
    description = serializers.CharField()
    price = serializers.IntegerField()

class BookCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=300)
    description = serializers.CharField()
    price = serializers.IntegerField()

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Narx 0 dan kichik bo'lmasin")
        return value

    def validate_title(self, value):
        if value=="Github":
            raise serializers.ValidationError("Github bo'lmasin")
        return value

    def validate_description(self, value):
        if value=="Gitlab":
            raise serializers.ValidationError("Gitlab bo'lmasin")
        return value

    def create(self, validated_data):
        return Book.objects.create(**validated_data)


# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def get_name(self):
#         return self.name
#
# obj=Person("John",20)
#
# class PersonSerializer(serializers.Serializer):
#     name = serializers.CharField(max_length=50)
#     age = serializers.IntegerField()
#
# ser=PersonSerializer(obj)
# json = JSONRenderer().render(ser.data)
# print(json)
