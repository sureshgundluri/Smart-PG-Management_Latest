from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Profile, Role


User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    role = serializers.CharField(write_only=True)
    mobile_number = serializers.CharField(required=False, allow_blank=True)
    office_address = serializers.CharField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True,style={"input_type":"password"})
    class Meta:
        model = User
        fields = ['username','email','password','role','mobile_number','office_address']

    def create(self, validated_data):
        role_name = validated_data.pop('role')
        mobile_number = validated_data.pop("mobile_number", "")
        office_address = validated_data.pop("office_address", "")
        try:
            role = Role.objects.get(name__iexact=role_name)
        except Role.DoesNotExist:
            raise serializers.ValidationError({"role": "Invalid role name."})

        # if role is Admin - make superuser
            

        # create User
         # if role is Admin → create superuser
        if role.name == "Admin":
            user = User.objects.create_superuser(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email'],
        )
        else:
            user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email'],
        )

        Profile.objects.create(
            user= user,
            role= role,
            mobile_number= mobile_number,
            office_address= office_address
        )
        return user
    
# Profile Serializer
class ProfileSerializer(serializers.ModelSerializer):
    role = serializers.StringRelatedField()  # shows role name

    class Meta:
        model = Profile
        fields = ["role", "mobile_number", "office_address"]

# User Serializer (with Profile)

class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()
    class Meta:
        model = User
        fields = ["id", "username", "email", "date_joined", "profile"]

