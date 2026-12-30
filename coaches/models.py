from django.db import models


class Coach(models.Model):

    name = models.CharField(max_length=100)

    specialization = models.CharField(max_length=150)

    bio = models.TextField()

    experience = models.PositiveIntegerField(
        help_text="Experience in years"
    )

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
    
    
    
    
    
    
    
    
    