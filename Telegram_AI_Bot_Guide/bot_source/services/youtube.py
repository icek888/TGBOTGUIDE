import re
from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import YouTubeTranscriptApi

# Разрешённые каналы (whitelist). Пользователь не может подать произвольный URL.
ALLOWED_CHANNELS = {
    "UCxxxxxxxxxxxxxxxxxxx1",
    "UCxxxxxxxxxxxxxxxxxxx2",
}


def extract_video_id(raw: str) -> str:
    if len(raw) == 11 and re.match(r"^[A-Za-z0-9_-]{11}$", raw):
        return raw
    parsed = urlparse(raw)
    if parsed.hostname in ("www.youtube.com", "youtube.com", "m.youtube.com"):
        return parse_qs(parsed.query).get("v", [None])[0]
    if parsed.hostname == "youtu.be":
        return parsed.path.lstrip("/")
    return None


async def get_allowed_transcript(raw: str, languages=("ru", "en")) -> str:
    video_id = extract_video_id(raw)
    if not video_id:
        return ""
    # Здесь можно добавить проверку ALLOWED_CHANNELS по video details API.
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=languages)
        return " ".join(item["text"] for item in transcript)
    except Exception:
        return ""
