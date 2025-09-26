from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import User

# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True, min_length=8)
#     class Meta:
#         model = User
#         fields = ('id','username','email','password','role')
#     def create(self, validated_data):
#         user = User(username=validated_data['username'], email=validated_data.get('email',''), role=validated_data.get('role','user'))
#         user.set_password(validated_data['password'])
#         user.save()
#         return user



class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        max_length=150,
        validators=[UniqueValidator(queryset=User.objects.all(), message="Username already taken.")]
    )
    email = serializers.EmailField(
        validators=[UniqueValidator(queryset=User.objects.all(), message="Email already used.")]
    )
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('id','username','email','password','role')

    def create(self, validated_data):
        user = User(username=validated_data['username'], email=validated_data['email'], role=validated_data.get('role','user'))
        user.set_password(validated_data['password'])
        user.save()
        return user
