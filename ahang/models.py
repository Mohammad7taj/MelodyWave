from django.db import models
import uuid



class Category(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()

    def __str__(self):
        return f'{self.name}'


class Author(models.Model):
    name = models.CharField(max_length=30, verbose_name='نام خواننده')
    ask = models.ImageField(upload_to='khan', default='default2.jpg',null=True, blank=True)
    def __str__(self):
        return f"{self.name}"     


class Ahang(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=50)
    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True)
    category = models.ForeignKey('Category', on_delete=models.PROTECT)
    mosic = models.FileField(upload_to='songs/', verbose_name='فایل صوتی',null=True, blank=True)
    matn = models.TextField(default='متن اهنگ')
    cover = models.ImageField(upload_to='cover', default='default.jpg')


    def __str__(self):
        return f'{self.title}'






 






