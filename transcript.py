from youtube_transcript_api import YouTubeTranscriptApi
import re

def get_video_id(url):
    pattern = r"v=([^&]+)"
    match = re.search(pattern, url)
    return match.group(1)

def get_transcript(url):
    video_id = get_video_id(url)

    transcript = YouTubeTranscriptApi.get_transcript(video_id)

    text = " ".join([item["text"] for item in transcript])

    return text