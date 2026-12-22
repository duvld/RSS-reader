from django.urls import path

from playlists.views import CreatePlaylistView

urlpatterns = [
    path("playlists/", CreatePlaylistView.as_view(), name="create-playlist")
]
