from django.db import models


class SavedEvent(models.Model):
    event_id = models.CharField(max_length=100, blank=True)
    name = models.CharField(max_length=200)
    image = models.URLField(max_length=500, blank=True)
    date = models.CharField(max_length=50, blank=True)
    time = models.CharField(max_length=20, blank=True)
    venue = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=200, blank=True)
    url = models.URLField(max_length=500, blank=True)
    note = models.TextField(blank=True)
    saved_at = models.DateTimeField(auto_now_add=True, blank=True)

    def __str__(self):
        return self.name