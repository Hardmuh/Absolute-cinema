from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
    )


    phone = models.CharField('Телефон', max_length=50, unique=True,blank=True)
    tg_username = models.CharField('Telegram', max_length=100, blank=True)
    address = models.TextField('Адрес',blank=True)


    def __str__(self):
        return f'Профиль: {self.user.username}'


