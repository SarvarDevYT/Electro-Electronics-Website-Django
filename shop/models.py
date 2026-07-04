from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ism")
    age = models.PositiveIntegerField(verbose_name="Yosh")
    email = models.EmailField(verbose_name="Email")
    birth_date = models.DateField(verbose_name="Tug'ilgan kuni")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Shaxs"
        verbose_name_plural = "Shaxslar"


class Product(models.Model):
    BADGE_CHOICES = [
        ('none', 'Hech narsa'),
        ('new', 'New'),
        ('sale', 'Sale'),
    ]

    name = models.CharField(max_length=200, verbose_name="Mahsulot nomi")
    category = models.CharField(max_length=100, verbose_name="Kategoriya")
    image = models.ImageField(upload_to='products/', verbose_name="Rasm", blank=True, null=True)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Eski narx ($)", blank=True, null=True)
    new_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Yangi narx ($)")
    badge = models.CharField(max_length=10, choices=BADGE_CHOICES, default='none', verbose_name="Badge (New/Sale)")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

