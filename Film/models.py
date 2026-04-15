from django.db import models


class genre(models.Model):
    name = models.CharField(max_length=200)
    class Meta:
        verbose_name='Жанр'
        verbose_name_plural='Жанры'
    def __str__(self):
        return self.name



class Film(models.Model):
    title = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    year = models.IntegerField(default=1999)
    genres= models.ManyToManyField(genre,related_name='films',blank=True)


    class Meta:
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'

    def __str__(self):
        return self.title






