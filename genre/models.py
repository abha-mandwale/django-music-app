from django.db import models

# Create your models here.
class Genre(models.Model):
    genre_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        existing_genre = Genre.objects.filter(name=self.name).first()
        if existing_genre:
            return "Genre with this name already exists."   
        else:
            try:
                super().save(*args, **kwargs)
                return "Genre saved successfully."
            except Exception:
                return "Failed to save genre."


