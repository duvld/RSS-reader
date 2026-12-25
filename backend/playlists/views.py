from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from playlists import serializers
from playlists.services import create_playlist


class CreatePlaylistView(APIView):
    def post(self, request):
        serializer = serializers.CreatePlaylistSerializer(data=request.data)
        if serializer.is_valid():
            validated_data = serializer.validated_data
            playlist = create_playlist(validated_data["feeds"])

            return Response({"id": playlist.identifier}, status=status.HTTP_201_CREATED)
        else:
            return Response(
                {"message": "One or more feed URLs are invalid."},
                status=status.HTTP_400_BAD_REQUEST,
            )
