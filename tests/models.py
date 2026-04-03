from django.db import models

from ltree.models import LTreeMPTTMixin, LTreeTreebeardMixin


class TreebeardCategory(LTreeTreebeardMixin):
    """Test model using the Treebeard-compatible mixin."""

    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, blank=True)

    class Meta(LTreeTreebeardMixin.Meta):
        pass

    def __str__(self):
        return self.name


class MPTTTag(LTreeMPTTMixin):
    """Test model using the MPTT-compatible mixin."""

    name = models.CharField(max_length=255)

    class Meta(LTreeMPTTMixin.Meta):
        pass

    def __str__(self):
        return self.name
