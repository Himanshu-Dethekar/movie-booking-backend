from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.shortcuts import get_object_or_404
from django.db import transaction, IntegrityError

from .models import Movie, Show, Booking
from .serializers import SignupSerializer, MovieSerializer, ShowSerializer, BookingSerializer


# ------------------------------------------------------------
# SIGNUP
# ------------------------------------------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({"message": "User registered successfully"}, status=201)

    return Response(serializer.errors, status=400)


# ------------------------------------------------------------
# MOVIES LIST
# ------------------------------------------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def list_movies(request):
    movies = Movie.objects.all()
    serializer = MovieSerializer(movies, many=True)
    return Response(serializer.data)


# ------------------------------------------------------------
# SHOWS FOR A MOVIE
# ------------------------------------------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def movie_shows(request, id):
    shows = Show.objects.filter(movie_id=id)
    serializer = ShowSerializer(shows, many=True)
    return Response(serializer.data)


# ------------------------------------------------------------
# BOOK A SEAT
# ------------------------------------------------------------
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def book_seat(request, id):
    show = get_object_or_404(Show, id=id)
    seat_number = request.data.get("seat_number")

    if seat_number is None:
        return Response({"error": "seat_number is required"}, status=400)

    try:
        seat_number = int(seat_number)
    except:
        return Response({"error": "seat_number must be an integer"}, status=400)

    if seat_number < 1 or seat_number > show.total_seats:
        return Response({"error": f"seat_number must be between 1 and {show.total_seats}"}, status=400)

    try:
        with transaction.atomic():

            current_booked = Booking.objects.select_for_update().filter(show=show, status='booked').count()
            if current_booked >= show.total_seats:
                return Response({"error": "Show is fully booked"}, status=400)

            booking = Booking.objects.create(
                user=request.user,
                show=show,
                seat_number=seat_number,
                status='booked'
            )

        serializer = BookingSerializer(booking)
        return Response(serializer.data, status=201)

    except IntegrityError:
        return Response({"error": "Seat already booked"}, status=400)


# ------------------------------------------------------------
# CANCEL BOOKING
# ------------------------------------------------------------
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_booking(request, id):
    booking = get_object_or_404(Booking, id=id)

    if booking.user != request.user:
        return Response({"error": "You cannot cancel someone else's booking"}, status=403)

    if booking.status == "cancelled":
        return Response({"error": "Booking already cancelled"}, status=400)

    booking.status = "cancelled"
    booking.save()

    return Response({"message": "Booking cancelled successfully"})


# ------------------------------------------------------------
# MY BOOKINGS
# ------------------------------------------------------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data)
