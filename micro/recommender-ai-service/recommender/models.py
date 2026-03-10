from django.db import models

class RecommendationLog(models.Model):
    customer_id = models.IntegerField()
    source = models.CharField(max_length=100, default='top_rated')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'recommendation_logs'
