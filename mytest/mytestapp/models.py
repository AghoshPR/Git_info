from django.db import models

# Create your models here.

class Author(models.Model):

    name = models.CharField(max_length=20)
    country = models.CharField(max_length=20)

class Book(models.Model):

    title=models.CharField(max_length=20)
    publish_date =models.DateField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')


    def __str__(self):
        return self.title
    
class Library(models.Model):

    library_name=models.CharField(max_length=20)
    location = models.CharField(max_length=20)
    books = models.ManyToManyField(Book,related_name='libraries')

    def __str__(self):
        return self.library_name