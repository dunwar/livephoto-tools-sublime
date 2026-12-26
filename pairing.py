"""Pure Live Photo pairing check: still-image XMP ContentIdentifier vs
movie com.apple.quicktime.content.identifier. No network, stdlib only.
Same check as https://livephotopro.com/video-to-live-photo"""
import re
UUID_RE = re.compile(rb"[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}")
def image_identifier(data):
    m = re.search(rb"ContentIdentifier[\"'=:\s>]+([0-9A-Fa-f-]{36})", data)
    return m.group(1).decode().upper() if m else None
def movie_identifier(data):
    i = data.find(b"com.apple.quicktime.content.identifier")
    if i < 0: return None
    m = UUID_RE.search(data[i:i+512])
    return m.group(0).decode().upper() if m else None
def check_pair(image_data, movie_data):
    a, b = image_identifier(image_data), movie_identifier(movie_data)
    return {"image_id": a, "movie_id": b, "paired": bool(a and b and a == b)}
