from django.db import transaction

from playlists.models import Feed, Playlist


def create_playlist(feed_urls: list[str]) -> Playlist:
    """Assumes supplied url array is cleaned and normalized"""
    with transaction.atomic():
        playlist = Playlist.objects.create()

        feeds = []

        for url in feed_urls:
            feed = Feed.objects.get_or_create(url=url)
            feeds.append(feed[0])

        playlist.feeds.add(*feeds)

        return playlist

def fetch_feeds(feed_urls: list[str])
