import django_filters
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.request import Request
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer

# -----------------------------
# Pagination class
# -----------------------------
class StandardResultsSetPagination(PageNumberPagination):
    """
    Standard pagination for API results.

    Attributes:
        page_size (int): Default number of items per page.
        page_size_query_param (str): Query parameter name to allow client to override page size.
        max_page_size (int): Maximum allowed items per page.
    """
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100

# -----------------------------
# Filter for Movie model
# -----------------------------
class MovieFilter(django_filters.FilterSet):
    """
    FilterSet for Movie model to allow searching and filtering.

    Supported filters:
        - title: case-insensitive partial match
        - genre: case-insensitive partial match
        - director: case-insensitive partial match
        - release_year: exact match
        - rating: exact match
    """
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")
    genre = django_filters.CharFilter(field_name="genre", lookup_expr="icontains")
    director = django_filters.CharFilter(field_name="director", lookup_expr="icontains")
    release_year = django_filters.NumberFilter(field_name="release_year")
    rating = django_filters.NumberFilter(field_name="rating")

    class Meta:
        model = Movie
        fields = ["title", "genre", "rating", "director", "release_year"]

# -----------------------------
# Swagger pagination parameters
# -----------------------------
page_param = openapi.Parameter(
    name="page",
    in_=openapi.IN_QUERY,
    type=openapi.TYPE_INTEGER,
    description="Page number for pagination",
    required=False,
)

page_size_param = openapi.Parameter(
    name="page_size",
    in_=openapi.IN_QUERY,
    type=openapi.TYPE_INTEGER,
    description="Number of results per page (max 100)",
    required=False,
)

# -----------------------------
# Movies List/Create View
# -----------------------------
class MovieListCreateView(ListCreateAPIView):
    """
    API endpoint to list all movies or create a new movie.

    Features:
        - Supports pagination
        - Supports ordering by specific fields
        - Swagger documentation included
    """
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [OrderingFilter]
    ordering_fields = [
        'id', 'title', 'release_year', 'rating', 'directory', 'genre', 'created_at', 'updated_at'
    ]
    ordering = ['title']

    @swagger_auto_schema(
        operation_id="list_movies",
        manual_parameters=[
            page_param,
            page_size_param,
            openapi.Parameter(
                name="ordering",
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                description="Order results by field. Use '-' prefix for descending. E.g. '-release_year'"
            )
        ],
        responses={200: MovieSerializer(many=True)}
    )
    def get(self, request: Request, *args, **kwargs) -> Response:
        """
        Retrieve a paginated list of all movies.

        Returns:
            Response: List of serialized Movie objects.
        """
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="create_movie",
        request_body=MovieSerializer,
        responses={201: MovieSerializer},
    )
    def post(self, request: Request, *args, **kwargs) -> Response:
        """
        Create a new movie record.

        Args:
            request (Request): HTTP request containing movie data.

        Returns:
            Response: The created Movie object.
        """
        return super().post(request, *args, **kwargs)

# -----------------------------
# Movie Search View
# -----------------------------
class MovieSearchList(ListAPIView):
    """
    API endpoint to search for movies based on filters.

    Supports:
        - Filtering by title, genre, director, release year, rating
        - Pagination
        - Ordering
    """
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = MovieFilter
    ordering_fields = [
        'id', 'title', 'release_year', 'rating', 'directory', 'genre', 'created_at', 'updated_at'
    ]
    ordering = ['title']

    @swagger_auto_schema(
        operation_id="search_movies",
        manual_parameters=[
            page_param,
            page_size_param,
            openapi.Parameter(name="title", in_=openapi.IN_QUERY, type=openapi.TYPE_STRING),
            openapi.Parameter(name="genre", in_=openapi.IN_QUERY, type=openapi.TYPE_STRING),
            openapi.Parameter(name="director", in_=openapi.IN_QUERY, type=openapi.TYPE_STRING),
            openapi.Parameter(name="release_year", in_=openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter(name="rating", in_=openapi.IN_QUERY, type=openapi.TYPE_NUMBER),
            openapi.Parameter(
                name="ordering",
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                description="Order results by field. Use '-' prefix for descending. E.g. '-release_year'"
            ),
        ],
        responses={200: MovieSerializer(many=True)},
    )
    def get(self, request: Request, *args, **kwargs) -> Response:
        """
        Perform a filtered search of movies.

        Returns:
            Response: Paginated and filtered list of Movie objects.
        """
        return super().get(request, *args, **kwargs)

# -----------------------------
# Movie Detail View
# -----------------------------
class MovieDetailView(RetrieveUpdateDestroyAPIView):
    """
    API endpoint to retrieve, update, or delete a single movie by ID.
    """
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

    @swagger_auto_schema(
        operation_id="retrieve_movie",
        responses={200: MovieSerializer, 404: "Not Found"},
    )
    def get(self, request: Request, *args, **kwargs) -> Response:
        """
        Retrieve a single movie.

        Returns:
            Response: Serialized Movie object.
        """
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="update_movie",
        request_body=MovieSerializer,
        responses={200: MovieSerializer, 400: "Bad Request", 404: "Not Found"},
    )
    def put(self, request: Request, *args, **kwargs) -> Response:
        """
        Update an existing movie.

        Returns:
            Response: Updated Movie object.
        """
        return super().put(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="delete_movie",
        responses={204: "No Content", 404: "Not Found"},
    )
    def delete(self, request: Request, *args, **kwargs) -> Response:
        """
        Delete a movie.

        Returns:
            Response: HTTP 204 if deleted.
        """
        return super().delete(request, *args, **kwargs)

# -----------------------------
# Reviews List/Create View
# -----------------------------
class ReviewListCreateView(ListCreateAPIView):
    """
    API endpoint to list all reviews or create a new review.

    Supports:
        - Filtering by movie ID
        - Pagination
        - Ordering
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [OrderingFilter]
    ordering_fields = ['id', 'created_at', 'updated_at', 'rating', 'username']
    ordering = ['-updated_at']

    @swagger_auto_schema(
        operation_id="list_reviews",
        manual_parameters=[
            openapi.Parameter(
                name="movie_id",
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_INTEGER,
                description="Filter reviews by movie ID",
                required=False
            ),
            page_param,
            page_size_param,
            openapi.Parameter(
                name="ordering",
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                description="Order reviews by field. Use '-' prefix for descending. E.g. '-created_at'",
                required=False
            ),
        ],
        responses={200: ReviewSerializer(many=True)}
    )
    def get(self, request: Request, *args, **kwargs):
        """
        Retrieve a paginated list of reviews, optionally filtered by movie ID.

        Returns:
            Response: List of serialized Review objects.
        """
        movie_id = request.query_params.get("movie_id")
        if movie_id:
            # Filter reviews by movie if movie_id query param is provided
            self.queryset = self.queryset.filter(movie_id=movie_id)
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="create_review",
        request_body=ReviewSerializer,
        responses={201: ReviewSerializer}
    )
    def post(self, request: Request, *args, **kwargs):
        """
        Create a new review for a movie.

        Returns:
            Response: The created Review object.
        """
        return super().post(request, *args, **kwargs)

# -----------------------------
# Review Detail View
# -----------------------------
class ReviewDetailView(RetrieveUpdateDestroyAPIView):
    """
    API endpoint to retrieve, update, or delete a single review by ID.
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    @swagger_auto_schema(
        operation_id="retrieve_review",
        responses={200: ReviewSerializer, 404: "Not Found"}
    )
    def get(self, request: Request, *args, **kwargs):
        """
        Retrieve a single review.

        Returns:
            Response: Serialized Review object.
        """
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="update_review",
        request_body=ReviewSerializer,
        responses={200: ReviewSerializer, 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request: Request, *args, **kwargs):
        """
        Update an existing review.

        Returns:
            Response: Updated Review object.
        """
        return super().put(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="delete_review",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request: Request, *args, **kwargs):
        """
        Delete a review.

        Returns:
            Response: HTTP 204 if deleted.
        """
        return super().delete(request, *args, **kwargs)
