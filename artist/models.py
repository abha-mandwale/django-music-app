from django.db import models

# Create your models here.
class Artist(models.Model):

    artist_id = models.AutoField(primary_key=True)
    artist_name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)    
    photo = models.ImageField(upload_to='artist_photos/', null=True, blank=True)
    genres = models.ManyToManyField('genre.Genre', related_name='artists', blank=True)


    def __str__(self):
        return f"{self.artist_name} - {self.bio}"

    def save(self,*args,**kwargs):
        existing_artist = Artist.objects.filter(artist_name=self.artist_name).first()
        if existing_artist:
            return "Artist with this name already exists." 
        else:
            try:
                super().save(*args, **kwargs)
                return "Artist saved successfully."
            except Exception:
                return "Failed to save artist."
                
    def list(self):
        return Artist.objects.all()

