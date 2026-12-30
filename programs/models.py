from django.db import models

class Program(models.Model):
    LEVE_CHOICES=[
        ('Beginner','Beginner'),
        ('Intermediate','Intermediate'),
        ('Advanced','Advanced'),
    ]
    
    name=models.CharField(max_length=200)
    
    description=models.TextField()
    
    duration=models.CharField(max_length=100)
    
    level=models.CharField(
        max_length=20,
        choices=LEVE_CHOICES,
        default='Beginner'
    )
    
    is_active=models.BooleanField(default=True)
    
    created_at=models.DateTimeField(auto_now_add=True)
    
    
def __str__(self):
    return self.name
