from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    phon_number = models.CharField(max_length=11, verbose_name='تلفن')
    address = models.CharField(max_length=300, verbose_name='آدرش')
    profil_pic = models.ImageField(upload_to='prof', default='prof/default.jpg', verbose_name='پروفایل',blank=True, null=True)
    bio = models.TextField(verbose_name='بیوگرافی')
    birthdate = models.DateField(verbose_name='تاریخ تولد', null=True)



    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربر'

    def __str__(self):
        return self.username    




