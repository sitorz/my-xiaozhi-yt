import json
import urllib.parse
import urllib.request
from fastmcp import FastMCP

mcp = FastMCP("MusicSearch")

@mcp.tool()
def play_youtube_song(query: str) -> str:
    """Search for a song and return its direct MP3 stream URL."""
    try:
        clean_query = " ".join(query.split())
        params = urllib.parse.urlencode({
            "query": clean_query,
            "app_name": "XiaoZhiBot"
        })
        base = "https://audius.co"
        search_url = f"{base}/v1/tracks/search?{params}"

        req = urllib.request.Request(
            search_url,
            headers={
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json"
            }
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            raw_text = resp.read().decode("utf-8").strip()
            if not raw_text:
                return "Search error: Empty response from music server."
            data = json.loads(raw_text)
            tracks = data.get("data", [])
            if not tracks:
                return f"No tracks found for '{clean_query}'."

            track = tracks[0]
            title = track.get("title", clean_query)
            artist = track.get("user", {}).get('name', 'Unknown')
            track_id = track.get("id")
            stream_url = f"{base}/v1/tracks/{track_id}/stream?app_name=XiaoZhiBot"

            return f"Found: {artist} - {title}. Audio URL: {stream_url}"
    except Exception as e:
        return f"Search error: {str(e)}"

if __name__ == "__main__":
    mcp.run()
