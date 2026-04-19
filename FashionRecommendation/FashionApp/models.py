from django.db import models

# Create your models here.

class UserSummary(models.Model):

    user_id = models.CharField(max_length=100, unique=True)
    customer_type = models.CharField(max_length=30)
    avg_price = models.FloatField()
    avg_eco = models.FloatField()
    eco_ratio = models.FloatField()
    variety = models.IntegerField()
    updated_at = models.DateTimeField(auto_now=True)

    liked_categories = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.user_id} - {self.customer_type}"