from rest_framework import serializers
from .models import Film

class FilmSerializer(serializers.ModelSerializer):
    price_with_discount = serializers.SerializerMethodField()

    class Meta:
        model = Film
        fields = ['id', 'title', 'price', 'price_with_discount']

    def get_price_with_discount(self, obj):
        return float(obj.price) * 0.8