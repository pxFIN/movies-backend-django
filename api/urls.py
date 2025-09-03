from django.urls import path
from api import views

app_name = "api"
urlpatterns = [
    path(r"movies/", views.MovieListCreateView.as_view(), name='movie-list-create'),
    path(r"movies/<int:pk>/", views.MovieDetailView.as_view(), name='movie-detail'),
    path(r"movies/search/", views.MovieSearchList.as_view(), name='movie-search'),
    path(r"reviews/", views.ReviewListCreateView.as_view(), name="review-list-create"),
    path(r"reviews/<int:pk>/", views.ReviewDetailView.as_view(), name="review-detail"),
]
