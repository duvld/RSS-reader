from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from playlists.serializers import CreatePlaylistSerializer
from playlists.services import create_playlist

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


class CreatePlaylistTest(TestCase):
    def test_create_playlist_from_different_urls(self):
        feeds = [
            "https://example.com/rss1",
            "https://example.com/rss2",
            "https://example.com/rss3",
        ]

        playlist = create_playlist(feeds)

        self.assertEqual(
            sorted(playlist.feeds.values_list("url", flat=True)), sorted(feeds)
        )

    def test_create_playlist_with_duplicate_params(self):
        feeds = [
            "https://example.com/rss1",
            "https://example.com/rss1",
            "https://example.com/rss3",
        ]

        expected_feeds = [
            "https://example.com/rss1",
            "https://example.com/rss3",
        ]

        playlist = create_playlist(feeds)

        self.assertEqual(
            sorted(playlist.feeds.values_list("url", flat=True)),
            sorted(expected_feeds),
        )


class CreatePlaylistSerializerTest(TestCase):
    def test_accepts_https(self):
        https_payload = {"feeds": ["https://good.one/"]}
        serializer = CreatePlaylistSerializer(data=https_payload)

        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data, https_payload)
        self.assertEqual(serializer.errors, {})

    def test_rejects_http(self):
        http_payload = {"feeds": ["http://bad.one/", "https://good.one/"]}
        serializer = CreatePlaylistSerializer(data=http_payload)

        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.validated_data, {})
        self.assertIn("feeds", serializer.errors)

    def test_rejects_gibberish(self):
        gibberish_payload = {"feeds": ["hdfa://asdfda.com/"]}
        serializer = CreatePlaylistSerializer(data=gibberish_payload)

        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.validated_data, {})
        self.assertIn("feeds", serializer.errors)

    def test_rejects_empty(self):
        empty_payload = {"feeds": []}
        serializer = CreatePlaylistSerializer(data=empty_payload)

        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.validated_data, {})
        self.assertIn("feeds", serializer.errors)


@override_settings(ALLOWED_HOSTS=["testserver"])
class CreatePlaylistViewTest(TestCase):
    def setUp(self):
        self.api_client: APIClient = APIClient()

    def test_create_playlist_success(self):
        feeds = ["https://good.one/", "https://also-good.one"]
        response = self.api_client.post(
            "/api/playlists/",
            {"feeds": feeds},
            format="json",
        )

        self.assertEqual(response.status_code, 201)

        db_feeds = sorted(
            Playlist.objects.get(pk=response.data["id"]).feeds.values_list(
                "url", flat=True
            )
        )
        self.assertEqual(db_feeds, sorted(feeds))

    def test_create_playlist_empty_payload(self):
        feeds = []
        response = self.api_client.post(
            "/api/playlists/",
            {"feeds": feeds},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertTrue(response.data["message"])
        self.assertEqual(response.data["message"], "One or more feed URLs are invalid.")
        self.assertEqual(Playlist.objects.count(), 0)

    def test_create_playlist_bad_url(self):
        feeds = ["https://good.one/", "http://bad.one"]
        response = self.api_client.post(
            "/api/playlists/",
            {"feeds": feeds},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertTrue(response.data["message"])
        self.assertEqual(response.data["message"], "One or more feed URLs are invalid.")
        self.assertEqual(Playlist.objects.count(), 0)
