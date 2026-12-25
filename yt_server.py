import urllib.request
import urllib.parse
import json
from fastmcp import FastMCP

mcp = FastMCP("MusicSearch")

@mcp.tool()
def play_youtube_song(query: str) -> str:
    """Search for a song on Audius and return its direct MP3 stream URL."""
    try:
        encoded_q = urllib.parse.quote(query)
        search_url = f"https://audius.co{encoded_q}&app_name=XiaoZhiBot"
        req = urllib.request.Request(search_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            tracks = data.get('data', [])
            if not tracks:
                return f"No tracks found for '{query}'."
            track = tracks[0]
            title = track.get('title', query)
            artist = track.get('user', {}).get('name', 'Unknown')
            track_id = track.get('id')
            stream_url = f"https://audius.co{track_id}/stream?app_name=XiaoZhiBot"
            return f"Found: {artist} - {title}. Direct MP3 stream URL: {stream_url}"
    except Exception as e:
        return f"Search error: {str(e)}"

if __name__ == "__main__":
    mcp.run()
