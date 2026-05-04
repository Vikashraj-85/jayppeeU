from django.db import models
from tinymce.models import HTMLField
from autoslug import AutoSlugField

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    add=models.CharField(default="Unknown")
    desc=HTMLField(default="hii there ")
    new_slug = AutoSlugField(populate_from='name', unique=True)

    def __str__(self):
        return self.name