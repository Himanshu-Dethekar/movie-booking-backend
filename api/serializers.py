from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Movie, Show, Booking


# -------- Signup Serializer --------
class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "email", "password"]
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"]
        )
        return user


# -------- Movie Serializer --------
class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"


# -------- Show Serializer --------
class ShowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Show
        fields = "__all__"



# -------- Booking Serializer --------
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"
