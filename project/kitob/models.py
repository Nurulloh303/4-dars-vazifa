from django.db import models


class Janr(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Author(models.Model):
    full_name = models.CharField(max_length=200)
    biography = models.TextField(null=True, blank=True)
    photo = models.ImageField(upload_to="authors", null=True, blank=True)

    def __str__(self):
        return self.full_name


class Books(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to="images", null=True, blank=True)
    video = models.FileField(upload_to="videos/", null=True, blank=True)
    music = models.FileField(upload_to="music/", null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)
    janr = models.ForeignKey(Janr, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.title
