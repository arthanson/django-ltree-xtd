from django.db import models

from ltree.models import LTreeTreebeardMixin


class Category(LTreeTreebeardMixin):
    """Example model using LTreeTreebeardMixin for a simple category hierarchy."""

    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField(blank=True)

    class Meta(LTreeTreebeardMixin.Meta):
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name
