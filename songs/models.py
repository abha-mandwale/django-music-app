from django.db import models

# Create your models here.
class Songs(models.Model):
    song_id = models.AutoField(primary_key=True)
    song_name = models.CharField(max_length=200)
    duration = models.DurationField()
    audio_file = models.FileField(upload_to='songs/',null=True, blank=True)
    album = models.ForeignKey('album.Album', on_delete=models.SET_NULL, null=True, blank=True, related_name='songs')
    artist = models.ManyToManyField('artist.Artist', related_name='songs', blank=True)
    genre  = models.ManyToManyField('genre.Genre', related_name='songs', blank=True)
    play_count = models.IntegerField(default=0)


    def __str__(self):
        return f"{self.song_name} - {self.duration} - {self.album}"

    def save(self,*args,**kwargs):
        existing_song = Songs.objects.filter(song_name=self.song_name).first()
        if existing_song:
            return "song with this name already exists"
        else:
            try:
                super().save(*args,**kwargs)
                return "song saved successfully"
            except Exception as e:
                print(f"Error occurred while saving song: {e}")
                return "Failed to save song"   


     
            