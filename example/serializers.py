from rest_framework import serializers

from example.models import Products


class ProductsCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=300)
    price = serializers.IntegerField()
    quantity = serializers.IntegerField()

    def create(self, validated_data):
        return Products.objects.create(**validated_data)


    def validate_price(self, price):
        if price <= 0:
            raise serializers.ValidationError('Price must be greater than 0')
        return price

class ProductsListSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=300)
    price = serializers.IntegerField()
    quantity = serializers.IntegerField()

class ProductsRetrieveSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=300)
    price = serializers.IntegerField()
    quantity = serializers.IntegerField()

class ProductsUpdateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=300)
    price = serializers.IntegerField()
    quantity = serializers.IntegerField()


    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.price = validated_data.get('price', instance.price)
        instance.quantity = validated_data.get('quantity', instance.quantity)
        instance.save()
        return instance


class ProductsDestroySerializer(serializers.Serializer):
    id = serializers.IntegerField()
