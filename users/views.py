from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import render, get_object_or_404
from .models import User, AudioFile
from .serializers import UserSerializer, UserListSerializer, AudioFileSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_serializer_class(self):
        if self.action == 'list':
            return UserListSerializer
        return UserSerializer

    @action(detail=True, methods=['get'])
    def audio_files(self, request, pk=None):
        user = self.get_object()
        audio_files = user.audio_files.all()
        serializer = AudioFileSerializer(audio_files, many=True, context={'request': request})
        return Response(serializer.data)


class AudioFileViewSet(viewsets.ModelViewSet):
    queryset = AudioFile.objects.all()
    serializer_class = AudioFileSerializer
    parser_classes = (MultiPartParser, FormParser)

    def get_queryset(self):
        queryset = AudioFile.objects.all()
        user_id = self.request.query_params.get('user', None)
        if user_id is not None:
            queryset = queryset.filter(user_id=user_id)
        return queryset

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    @action(detail=True, methods=['delete'])
    def delete_audio(self, request, pk=None):
        audio_file = self.get_object()
        audio_file.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


def index(request):
    users = User.objects.all()
    return render(request, 'index.html', {'users': users})


def user_detail(request, user_id):
    user = get_object_or_404(User, id=user_id)
    audio_files = user.audio_files.all()
    return render(request, 'user_detail.html', {'user': user, 'audio_files': audio_files})


def api_test(request):
    return render(request, 'api_test.html')
