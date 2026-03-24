from wsgiref.validate import validator

from django.contrib import admin
from django.core.exceptions import ValidationError
from django.db import models
from poetry.console.commands import self


class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(max_length=200, verbose_name='URL')
    is_active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

class Product(models.Model):
    """Модель описания продукта"""
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='Выберите категорию',
        related_name="products",
    )
    name = models.CharField(max_length=200, db_index=True, verbose_name='Наименование')
    image = models.ImageField(upload_to='products/%Y/%m/%d', blank=True, verbose_name='Фото')
    description = models.TextField(blank=True, verbose_name='Описание')
    slug = models.SlugField(max_length=200, verbose_name='URL')
    price = models.DecimalField(max_digits=15, decimal_places=2, verbose_name='Цена')
    available = models.BooleanField(default=True, verbose_name='Наличие')
    is_active = models.BooleanField(default=True, verbose_name="Активен")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)


    class Meta:
        ordering = ('name',)
        indexes = [
            models.Index(fields=['id', 'name']),
        ]
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        return self.name

class Hall(models.Model):
    name = models.CharField(max_length=100, verbose_name= 'Зал')
    row = models.IntegerField(verbose_name= 'Ряд')
    seats_in_row = models.IntegerField(verbose_name= 'Место')

    class Meta:
        ordering = ('name',)
        verbose_name = 'Зал'
        verbose_name_plural = 'Зал'


class Movie(models.Model):
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    class Meta:
        ordering = ('name',)
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильм'

class Session(models.Model):
    name = models.CharField(max_length=200, verbose_name = 'Название')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, verbose_name = 'Фильм')
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, verbose_name = 'Зал')
    datetime = models.DateTimeField(verbose_name = 'Время')
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name = 'Цена')

    class Meta:
        ordering = ('name',)
        verbose_name = 'Сессия'
        verbose_name_plural = 'Сессия'

class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)


class Ticket(models.Model):
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, verbose_name = 'Зал')
    name = models.CharField(max_length=200, verbose_name = 'Название')
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    session = models.ForeignKey(Session, on_delete=models.CASCADE, verbose_name = 'Сессия')
    row = models.IntegerField(verbose_name = 'Ряд')
    seat = models.IntegerField(verbose_name = 'Место')

    class Meta:
        unique_together = ['session', 'row', 'seat']
        ordering = ('name',)
        verbose_name = 'Билет'
        verbose_name_plural = 'Билет'
