from django.shortcuts import render
from .models import Film
from .serializers import FilmSerializer
from rest_framework.generics import (
    ListAPIView,
    RetrieveAPIView,
    CreateAPIView,
    UpdateAPIView,
    DestroyAPIView,)

class FilmListView(ListAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer

class FilmCreate(CreateAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer

class FilmDetail(RetrieveAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer

class FilmUpdate(UpdateAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer

class FilmDelete(DestroyAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer