from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class UserStats(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    tasks_created = models.IntegerField(default=0)
    tasks_deleted = models.IntegerField(default=0)
    tasks_edited = models.IntegerField(default=0)

    def __str__(self):
        return self.user.username