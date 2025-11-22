from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    # Authentication
    path('signup/', views.signup, name='signup'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Movies
    path('movies/', views.list_movies, name='movies'),
    path('movies/<int:id>/shows/', views.movie_shows, name='movie_shows'),

    # Booking
    path('shows/<int:id>/book/', views.book_seat, name='book_seat'),
    path('bookings/<int:id>/cancel/', views.cancel_booking, name='cancel_booking'),

    # User bookings
    path('my-bookings/', views.my_bookings, name='my_bookings'),
]
