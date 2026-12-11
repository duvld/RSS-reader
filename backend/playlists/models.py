import shortuuid
from django.db import models


# Django serializes callable defaults into migrations, so we need to use a module-level
# function so that it has a stable import path
def generate_identifier():
    return shortuuid.uuid()


class Playlist(models.Model):
    """A collection a RSS feeds with a unique identifier."""

    identifier = models.CharField(
        max_length=80, primary_key=True, default=generate_identifier
    )

    created_at = models.DateTimeField(auto_now_add=True)

    feeds = models.ManyToManyField("Feed", through="PlaylistFeed")


class Feed(models.Model):
    """Stores a unique RSS feed URL."""

    url = models.URLField(unique=True)


class PlaylistFeed(models.Model):
    """Through model link Feed to Playlist via a many-many relationship."""

    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE)
    feed = models.ForeignKey(Feed, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["playlist", "feed"], name="unique_playlist_feed"
            )
        ]
