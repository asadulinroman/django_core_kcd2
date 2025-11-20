import os
from django.db import models
import logging
logger = logging.getLogger('kcd2')

class Images(models.Model):
    name = models.CharField(max_length=30, unique=True, verbose_name='Название')
    path = models.ImageField(upload_to='images/', verbose_name='Изображение')
    size = models.PositiveBigIntegerField(verbose_name='Размер в байтах', editable=False)
    date = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey('Categories', on_delete=models.PROTECT)

    def save(self, *args, **kwargs):
        if not self.size:
            self.size = self.path.size
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.path:
            file_path = self.path.path
            if os.path.exists(file_path):
                os.remove(file_path)
            else:
                logger.warning(f"Файл: {file_path} не найден")
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.name

class Categories(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
