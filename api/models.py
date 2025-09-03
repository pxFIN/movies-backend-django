from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Movie(models.Model):

    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=255)
    release_year = models.PositiveSmallIntegerField()
    director = models.CharField(max_length=255)
    rating = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(10)
        ]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

class Review(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name="reviews"
    )
    username = models.CharField(max_length=100)
    review = models.TextField()
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.username} - {self.movie.title} ({self.rating}/10)"