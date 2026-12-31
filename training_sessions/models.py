
from django.db import models
from programs.models import Program
from coaches.models import Coach


class TrainingSession(models.Model):

    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name='training_sessions'
    )

    coach = models.ForeignKey(
        Coach,
        on_delete=models.CASCADE,
        related_name='training_sessions'
    )

    session_date = models.DateField()

    session_time = models.TimeField()

    capacity = models.PositiveIntegerField(default=10)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        booked_seats = self.reservations.exclude(
            status='Cancelled'
        ).count()

        available_seats = max(0, self.capacity - booked_seats)

        return (
            f"{self.program.name} | "
            f"Coach: {self.coach.name} | "
            f"Date: {self.session_date} | "
            f"Time: {self.session_time.strftime('%I:%M %p')} | "
            f"Available Seats: {available_seats}"
        )


class SessionReservation(models.Model):

    session = models.ForeignKey(
        TrainingSession,
        on_delete=models.CASCADE,
        related_name='reservations'
    )

    member_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    booked_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return f"{self.member_name} - {self.session}"
