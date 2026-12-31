
from django.db import models
from programs.models import Program


class Workout(models.Model):

    LEVEL_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]

    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name='workouts'
    )

    name = models.CharField(max_length=150)

    description = models.TextField()

    instructions = models.TextField()

    duration = models.PositiveIntegerField(
        help_text="Duration in minutes"
    )

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
