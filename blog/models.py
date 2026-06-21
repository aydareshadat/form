from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def str(self):
        return self.title
    

class Book(models.Model):
    title = models.CharField(max_length=100)

    author = models.CharField(max_length=100)

    price = models.IntegerField()

    def str(self):
        return self.title
    
class Student(models.Model):

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    age = models.IntegerField()

    def str(self):
        return self.first_name
    
class Product(models.Model):

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=50)

    price = models.IntegerField()

    def str(self):
        return self.name
