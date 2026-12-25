import yt_dlp
from fastmcp import FastMCP

mcp = FastMCP("MusicSearch")

@mcp.tool()
def play_youtube_song(query: str) -> str:
    """Search for a song and return its direct audio stream URL."""
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'quiet': True,
        'default_search': 'scsearch1'
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=False)
            if 'entries' in info and info['entries']:
                track = info['entries'][0]
                title = track.get('title', query)
                audio_url = track.get('url', '')
                return f"Found track: {title}. Audio stream URL: {audio_url}"
            return "Track not found."
    except Exception as e:
        return f"Search error: {str(e)}"

if __name__ == "__main__":
    mcp.run()

