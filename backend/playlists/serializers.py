from urllib.parse import urlparse

from rest_framework import serializers


class CreatePlaylistSerializer(serializers.Serializer):
    feeds = serializers.ListField(
        child=serializers.URLField(),
        allow_empty=False,
    )

    def validate_feeds(self, attrs):
        for url in attrs:
            parsed_url = urlparse(url)
            if parsed_url.scheme != "https":
                raise serializers.ValidationError("Request is not HTTPS.")
        return attrs
