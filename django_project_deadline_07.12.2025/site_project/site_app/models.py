
from django.db import models

class Starships(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    model = models.CharField(max_length=100, verbose_name="Модель")
    manufacturer = models.CharField(max_length=150, blank=True, verbose_name="Производитель")
    cost_in_credits = models.CharField(max_length=50, blank=True, verbose_name="Стоимость (в кредитах)")
    length = models.CharField(max_length=50, blank=True, verbose_name="Длина")
    max_atmosphering_speed = models.CharField(max_length=50, blank=True, verbose_name="Макс. скорость в атмосфере")
    crew = models.CharField(max_length=50, blank=True, verbose_name="Экипаж")
    passengers = models.CharField(max_length=50, blank=True, verbose_name="Пассажировместимость")
    cargo_capacity = models.CharField(max_length=50, blank=True, verbose_name="Грузоподъёмность")
    consumables = models.CharField(max_length=100, blank=True, verbose_name="Ресурсы (на сколько хватает)")
    hyperdrive_rating = models.CharField(max_length=20, blank=True, verbose_name="Класс гипердвигателя")
    MGLT = models.CharField(max_length=20, blank=True, verbose_name="MGLT")  # Modern Galactic Light Time
    starship_class = models.CharField(max_length=100, blank=True, verbose_name="Класс корабля")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Корабль"
        verbose_name_plural = "Корабли"


class Characters(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя")
    height = models.CharField(max_length=20, blank=True, verbose_name="Рост")
    mass = models.CharField(max_length=20, blank=True, verbose_name="Масса")
    hair_color = models.CharField(max_length=50, blank=True, verbose_name="Цвет волос")
    skin_color = models.CharField(max_length=50, blank=True, verbose_name="Цвет кожи")
    eye_color = models.CharField(max_length=50, blank=True, verbose_name="Цвет глаз")
    birth_year = models.CharField(max_length=20, blank=True, verbose_name="Год рождения")
    gender = models.CharField(max_length=20, blank=True, verbose_name="Пол")
    species = models.CharField(max_length=50, default="Human", verbose_name="Раса")
    starship = models.ForeignKey(
        Starships,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Корабль"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Персонаж"
        verbose_name_plural = "Персонажи"