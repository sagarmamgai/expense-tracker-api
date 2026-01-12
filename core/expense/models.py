from django.db import models
from django.conf import settings
class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Food'),
        ('travel', 'Travel'),
        ('shopping', 'Shopping'),
        ('other', 'Other'),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE
    )
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    category=models.CharField(max_length=20,choices=CATEGORY_CHOICES)
    date=models.DateField()
    description=models.TextField(blank=True)
    created_at=models.TimeField(auto_now_add=True)
    def __str__(self):
        return self.user - self.amount
    
class Meta:
    ordering = ['-date']
    
    