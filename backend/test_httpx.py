import asyncio

import feedparser
import httpx

SUPPORTED_MEDIA = {
    "image": {
        "image/jpeg",
        "image/png",
        "image/gif",
        "image/webp",
        "image/avif",
        "image/svg+xml",
        "image/bmp",
        "image/tiff",
        "image/x-icon",
    },
    "video": {
        "video/mp4",
        "video/webm",
        "video/ogg",
        "video/quicktime",
        "video/x-msvideo",
        "video/x-matroska",
        "video/3gpp",
    },
}


async def main():
    async with httpx.AsyncClient() as client:
        response = await client.get("http://localhost:8080/rss/basic")
        parsed = feedparser.parse(response.content)
        entries = parsed.entries

        articles = []
        for entry in entries:
            if entry.get("link") is not None and entry.get("link") != "":
                article = {
                    "title": entry.get("title") or "",
                    "description": entry.get("summary") or "",
                    "url": entry.get("link") or "",
                    "media": extract_media(entry.get("media_content")),
                }
                articles.append(article)
        print(articles)


# Media selection rules:
#
# | medium  | type                  | Result          |
# |---------|-----------------------|-----------------|
# | Missing | Supported image MIME  | Image candidate |
# | Missing | Supported video MIME  | Video candidate |
# | image   | Missing               | Image candidate |
# | video   | Missing               | Video candidate |
# | image   | Any                   | Image candidate |
# | video   | Any                   | Video candidate |
# | Missing | Unsupported / missing | Ignored         |
# |
# | Selection priority:
# | 1. First supported video wins.
# | 2. If no supported video exists, first image wins.
# | 3. If no suitable media exists, return None.
# |
# | Entries without a URL are ignored.
def extract_media(media_content):
    if media_content is not None:
        image = None
        for entry in media_content:
            medium = entry.get("medium")
            media_type = entry.get("type")
            url = entry.get("url")
            if url is not None and url != "":
                if medium is None:
                    if media_type in SUPPORTED_MEDIA["image"]:
                        if image is None:
                            image = {"type": "image", "url": url}
                    elif media_type in SUPPORTED_MEDIA["video"]:
                        return {"type": "video", "url": url}
                elif medium == "video":
                    return {"type": "video", "url": url}
                elif medium == "image":
                    if image is None:
                        image = {"type": "image", "url": url}
        return image


asyncio.run(main())
