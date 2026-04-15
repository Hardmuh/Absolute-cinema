from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True,min_length=8)
    password_confirm = serializers.CharField(write_only=True)
    phone = serializers.CharField(allow_blank=True)
    tg_username = serializers.CharField(allow_blank=True,required=False)
    address = serializers.CharField(allow_blank=True,required=False)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'password_confirm',
            'phone',
            'tg_username',
            'address',
        ]
    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError('Пароли не совпадают')
        return data
    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('password_confirm')

        user = User.objects.create_user(
            username=validated_data.pop('username'),
            email=validated_data.pop('email'),
            password=password,
        )

        UserProfile.objects.create(
              user=user,
            phone=validated_data.get('phone',''),
            tg_username=validated_data.get('tg_username',''),
            address=validated_data.get('address',''),
            )
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()