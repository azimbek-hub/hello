from django.db import models

class Hello(models.Model):
    message = models.TextField()
    def __str__(self):
        return self.message

class Hello2(models.Model):
    message = models.TextField()
    def __str__(self):
        return self.message
