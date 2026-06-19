from django.db import models

# Create your models here.
class Album(models.Model):
    album_id = models.AutoField(primary_key=True)
    album_name = models.CharField(max_length=100)
    cover_image = models.ImageField(upload_to='album_covers/', null=True, blank=True)
    release_date = models.DateField()

    def __str__(self):
        return f"{self.album_name}"

    def save(self,*args,**kwargs):
        existing_album = Album.objects.filter(album_name=self.album_name).first()
        if existing_album:
            return "Album with this name already exists." 
        else:
            try:
                super().save(*args, **kwargs)
                return "Album saved successfully."
            except Exception as e:
                return f"Error occurred while saving album: {e}"

    def list(self):
        return Album.objects.all()
