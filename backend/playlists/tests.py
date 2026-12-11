from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import Feed, Playlist


class PlaylistTest(TestCase):
    def test_identifier_is_generated(self):
        playlist = Playlist()

        self.assertIsNotNone(playlist.identifier)
        self.assertNotEqual(playlist.identifier, "")

class FeedTest(TestCase):
    def test_url_is_persisted(self):
        feed = Feed(url="https://example.com/rss")
        feed.save()

        self.assertIsNotNone(feed.pk)
        self.assertTrue(Feed.objects.filter(pk=feed.pk).exists())

    def test_duplicate_url_error(self):
        feed1 = Feed(url="https://example.com/rss")
        feed1.save()

        feed2 = Feed(url="https://example.com/rss")
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                feed2.save()
