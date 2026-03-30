from django.db import models

# Create your models here.
class Video(models.Model):
    title = models.CharField(max_length=200)
    embed_code = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.IntegerField(default=0)

    def _str_(self):
        return self.title