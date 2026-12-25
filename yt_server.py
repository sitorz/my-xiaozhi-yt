import json
import urllib.parse
import urllib.request
from fastmcp import FastMCP

mcp = FastMCP("MusicSearch")

@mcp.tool()
def play_youtube_song(query: str) -> str:
    """Search for a song and return its direct audio stream URL."""
    try:
        clean_query = " ".join(query.split())
        params = urllib.parse.urlencode({
            "term": clean_query,
            "media": "music",
            "entity": "song",
            "limit": 1
        })
        search_url = f"https://apple.com?{params}"

        req = urllib.request.Request(
            search_url,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            results = data.get("results", [])
            if not results:
                return f"No tracks found for '{clean_query}'."

            track = results[0]
            artist = track.get("artistName", "Unknown")
            title = track.get("trackName", clean_query)
            stream_url = track.get("previewUrl", "")

            if not stream_url:
                return f"Found {artist} - {title}, but no audio stream available."

            return f"Found: {artist} - {title}. Audio stream URL: {stream_url}"
    except Exception as e:
        return f"Search error: {str(e)}"

if __name__ == "__main__":
    mcp.run()
