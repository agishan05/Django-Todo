from django.db import models

class User(models.Model):
    USERNAME = models.CharField(max_length=20)
    PASSWORD = models.CharField(max_length=100)

    def str(self):
        return self.USERNAME


class Todo(models.Model):
    task = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)

    def str(self):
        return self.task