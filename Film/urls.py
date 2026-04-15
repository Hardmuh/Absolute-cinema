from django.urls import path
from .views import (
    FilmListView,
    FilmCreate,
    FilmDetail,
    FilmUpdate,
    FilmDelete

)

from Film.views import FilmListView

urlpatterns = [
    path('Film/', FilmListView.as_view(), name='Film-list'),
    path('Film/create/', FilmCreate.as_view(), name='Film-create'),
    path('Film/<int:pk>/', FilmDetail.as_view(), name='Film-detail'),
    path('Film/<int:pk>/update/', FilmUpdate.as_view(), name='Film-update'),
    path('Film/<int:pk>/delete/', FilmDelete.as_view(), name='Film-delete'),
    path('', FilmListView.as_view(), name='film'),
]