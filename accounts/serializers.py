from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from django.contrib.auth import authenticate

from .models import User, Post, Role, AccessRole


class UserRegistrationSerializer(serializers.ModelSerializer):
    '''Сериализатор для регистрации пользователя'''

    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password', 'password2']

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Паролей не совпадают."}
            )
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user

class UserLoginSerializer(serializers.Serializer):
    '''Сериализатор для входа'''
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        if email and password:
            user = authenticate(request=self.context.get('request'),
                                username=email, password=password)
            if not user:
                raise serializers.ValidationError('Неверный email или пароль')

            if not user.is_active:
                raise serializers.ValidationError(
                    'Учетная запись пользователя отключена.'
                )
            attrs['user'] = user
        else:
            raise serializers.ValidationError(
                'Необходимо указать адрес электронной почты и пароль.'
            )
        return attrs

class ProfileSerializer(serializers.ModelSerializer):
    '''Сериализатор для профиля пользователя'''
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'first_name', 'last_name']
        read_only_fields = ['email']

class ProfileUpdateSerializer(serializers.ModelSerializer):
    '''Сериализатор для обновления профиля пользователя'''

    class Meta:
        model = User
        fields = ['first_name', 'last_name']

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'
        # fields = ['id', 'title', 'content', 'author']

        read_only_fields  = ['author']


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = '__all__'

class AccessRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessRole
        fields = '__all__'




