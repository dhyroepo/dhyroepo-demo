from django.db import models
from django.utils import timezone


class TutorialCategory(models.Model):
    title_category = models.CharField(max_length=120)
    summary_category = models.CharField(max_length=120)
    category_slug = models.CharField(max_length=120)

    class Meta:
        verbose_name = "Categories"

    def __str__(self):
        return self.title_category

class TutorialSeries(models.Model):
    title_series = models.CharField(max_length=120)
    title_category = models.ForeignKey(TutorialCategory, default=1, verbose_name="Category", on_delete=models.SET_DEFAULT)
    summary_series = models.CharField(max_length=120)

    class Meta:
        verbose_name = "Series"

    def __str__(self):
        return self.title_series

class Sandra(models.Model):
    name = models.CharField(max_length=100)
    content = models.TextField()
    published = models.DateTimeField("date published", default=timezone.now)

    title_series = models.ForeignKey(TutorialSeries, default=1, verbose_name="Series", on_delete=models.SET_DEFAULT)
    title_slug = models.CharField(max_length=120, default=1)

    def __str__(self):
        return self.name
