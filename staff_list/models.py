from django.db import models
from django.utils.text import slugify


class Section(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Staff(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)  # Chef, Waiter, Manager, etc.
    section = models.ForeignKey(Section, on_delete=models.CASCADE, null=True, blank=True)
    bio = models.TextField(blank=True)
    hire_date = models.DateField()
    photo = models.ImageField(upload_to='staff_photos/', blank=True)

    slug = models.SlugField(blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Shift(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.staff.name} - {self.date}"

