import shortuuid
from django.db import models


class Playlist(models.Model):
    """A collection a RSS feeds with a unique identifier."""

    identifier = models.CharField(
        max_length=80, primary_key=True, default=shortuuid.uuid
    )
    created_at = models.DateTimeField(auto_now_add=True)


class Feed(models.Model):
    """Stores a unique RSS feed URL."""

    url = models.URLField(unique=True)


class PlaylistFeed(models.Model):
    """Through model links Feed to its Playlist via a many-many relationship."""

    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE)
    feed = models.ForeignKey(Feed, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["playlist", "feed"], name="unique_playlist_feed"
            )
        ]
