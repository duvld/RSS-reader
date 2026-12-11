from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import Feed, Playlist, PlaylistFeed


class PlaylistTest(TestCase):
    def test_identifier_is_generated(self):
        playlist = Playlist()

        self.assertTrue(playlist.identifier)


class FeedTest(TestCase):
    def test_duplicate_url_error(self):
        Feed.objects.create(url="https://example.com/rss")

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Feed.objects.create(url="https://example.com/rss")


class PlaylistFeedTest(TestCase):
    def test_cannot_add_same_feed_to_playlist_twice(self):
        feed = Feed.objects.create(url="https://example.com/rss")
        playlist = Playlist.objects.create()
        PlaylistFeed.objects.create(playlist=playlist, feed=feed)

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                PlaylistFeed.objects.create(playlist=playlist, feed=feed)
