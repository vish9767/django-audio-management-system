from django.db import models
from django.core.validators import FileExtensionValidator
import os


class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.username


class AudioFile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='audio_files')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    audio_file = models.FileField(
        upload_to='audio_files/%Y/%m/%d/',
        validators=[FileExtensionValidator(allowed_extensions=['mp3', 'wav', 'ogg', 'm4a', 'flac'])]
    )
    duration = models.FloatField(blank=True, null=True, help_text="Duration in seconds")
    file_size = models.IntegerField(blank=True, null=True, help_text="File size in bytes")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.title} - {self.user.username}"

    def save(self, *args, **kwargs):
        if self.audio_file:
            self.file_size = self.audio_file.size
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.audio_file:
            if os.path.isfile(self.audio_file.path):
                os.remove(self.audio_file.path)
        super().delete(*args, **kwargs)

    @property
    def file_name(self):
        return os.path.basename(self.audio_file.name)
