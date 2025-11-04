from rest_framework import serializers
from .models import User, AudioFile


class AudioFileSerializer(serializers.ModelSerializer):
    file_name = serializers.ReadOnlyField()
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = AudioFile
        fields = ['id', 'user', 'title', 'description', 'audio_file', 'file_name', 
                  'file_url', 'duration', 'file_size', 'uploaded_at', 'updated_at']
        read_only_fields = ['id', 'file_size', 'uploaded_at', 'updated_at']

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.audio_file and request:
            return request.build_absolute_uri(obj.audio_file.url)
        return None


class UserSerializer(serializers.ModelSerializer):
    audio_files = AudioFileSerializer(many=True, read_only=True)
    audio_files_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                  'phone', 'bio', 'created_at', 'updated_at', 'audio_files', 'audio_files_count']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_audio_files_count(self, obj):
        return obj.audio_files.count()


class UserListSerializer(serializers.ModelSerializer):
    audio_files_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'audio_files_count']

    def get_audio_files_count(self, obj):
        return obj.audio_files.count()
