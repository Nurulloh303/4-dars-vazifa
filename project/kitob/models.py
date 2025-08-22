from django.db import models


class Janr(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Books(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    views = models.IntegerField(default=0)
    image = models.ImageField(null=True, blank=True)
    video = models.FileField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)
    janr = models.ForeignKey(Janr, on_delete=models.CASCADE)
    def __str__(self):
        return self.title