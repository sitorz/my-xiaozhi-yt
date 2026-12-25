import yt_dlp
from fastmcp import FastMCP

mcp = FastMCP("YouTubeMusic")

@mcp.tool()
def play_youtube_song(query: str) -> str:
    """Search for a song on YouTube and return its direct audio stream URL."""
    ydl_opts = {
        'format': 'bestaudio[ext=m4a]/bestaudio/best',
        'noplaylist': True,
        'quiet': True,
        'default_search': 'ytsearch1',
        'extractor_args': {'youtube': {'player_client': ['android', 'web']}}
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=False)
            if 'entries' in info and info['entries']:
                video = info['entries'][0]
                title = video.get('title', query)
                audio_url = video.get('url', '')
                return f"Found track: {title}. Audio stream URL: {audio_url}"
            return "Track not found on YouTube."
    except Exception as e:
        return f"YouTube search error: {str(e)}"

if __name__ == "__main__":
    mcp.run()
