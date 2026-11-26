from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator, MinValueValidator

class MyUser(AbstractUser):
    phone = models.CharField(
        'Номер телефона', 
        max_length=17, 
        validators=[RegexValidator(r'^\+?1?\d{9,15}$', "Неверный формат номера")]
    )

class Service(models.Model):
    name = models.CharField('Название', max_length=255)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    duration = models.CharField('Длительность', max_length=100, default='1 месяц')
    image = models.ImageField('Изображение', upload_to='services/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.price} руб.)"

class Request(models.Model):
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    comment = models.CharField(max_length=255)
    status = models.IntegerField(choices=[(0,'Новая'),(1, 'Принята'),(2, 'Выполнена')], default=0)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)