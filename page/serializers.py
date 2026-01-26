from rest_framework import serializers
from .models import Product, Book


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

<<<<<<< HEAD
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
=======
class BookCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=300)
    description = serializers.CharField()
    price = serializers.IntegerField()
>>>>>>> 08e66a7b49026302e68b2b3567a522a739e9e8c5

    def create(self, validated_data):
        return Book.objects.create(**validated_data)


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

    # Field-level validations
    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                'Name cannot be empty or whitespace.'
            )
        if len(value) > 255:
            raise serializers.ValidationError(
                'Name cannot be longer than 255 characters.'
            )
        return value

    def validate_slug(self, value):
        if Product.objects.filter(slug=value).exists():
            raise serializers.ValidationError('Slug must be unique.')
        return value

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError('Price cannot be negative.')
        return value

    def validate_discount_price(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError('Discount price cannot be negative.')
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError('Stock cannot be negative.')
        return value

    def validate_weight(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError('Weight cannot be negative.')
        return value

    def validate_length(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError('Length cannot be negative.')
        return value

    def validate_width(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError('Width cannot be negative.')
        return value

    def validate_height(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError('Height cannot be negative.')
        return value

    def validate_rating(self, value):
        if value < 0 or value > 5:
            raise serializers.ValidationError('Rating must be between 0 and 5.')
        return value

    def validate_number_of_reviews(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'Number of reviews cannot be negative.'
            )
        return value

    # Object-level validation
    def validate(self, attrs):
        price = attrs.get('price')
        discount_price = attrs.get('discount_price')

        if discount_price is not None and price is not None:
            if discount_price > price:
                raise serializers.ValidationError({
                    "discount_price":
                    "Discount price cannot be greater than the regular price."
                })
        return attrs
