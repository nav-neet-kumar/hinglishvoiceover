import asyncio
import datetime
import os
import subprocess
import edge_tts
import feedparser
from google import genai

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
GITHUB_USER = "nav-neet-kumar"
REPO_NAME = "hinglishvoiceover"

FEEDS = [
    "https://techcrunch.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://feeds.bbci.co.uk/news/technology/rss.xml",
]

def fetch_top_headlines(limit_per_feed=3):
    items = []
    for url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:limit_per_feed]:
            items.append(f"- {entry.get('title', '')}: {entry.get('summary', '')[:250]}")
    return "\n".join(items)

def generate_hinglish_script(headlines_text: str) -> str:
    client = genai.Client(api_key=GEMINI_API_KEY)
    prompt = (
        "Pick the single most viral, interesting tech/AI story from the headlines below and write a "
        "45-second Instagram Reel voiceover script (around 100-120 words).\n\n"
        "STRICT RULES:\n"
        "1. Write in natural Indian Hinglish where Hindi words are written in Devanagari script and "
        "English tech terms/brand names stay in English script (e.g., 'Windows में एक नया AI feature आया है').\n"
        "2. Start with a strong 3-second hook.\n"
        "3. Output ONLY the spoken narration text—no stage directions, emojis, hashtags, or labels.\n\n"
        f"HEADLINES:\n{headlines_text}"
    )
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text.strip()

async def generate_audio(script_text: str, out_dir: str):
    raw_mp3 = os.path.join(out_dir, "raw_voice.mp3")
    final_wav = os.path.join(out_dir, "audio.wav")
    srt_path = os.path.join(out_dir, "captions.srt")

    communicate = edge_tts.Communicate(
        text=script_text,
        voice="hi-IN-MadhurNeural",
        rate="+14%",
        pitch="+3Hz",
    )
    submaker = edge_tts.SubMaker()

    with open(raw_mp3, "wb") as audio_file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_file.write(chunk["data"])
            elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)

    with open(srt_path, "w", encoding="utf-8") as srt_file:
        srt_file.write(submaker.get_srt())

    subprocess.run([
        "ffmpeg", "-y", "-i", raw_mp3,
        "-af", (
            "equalizer=f=120:width_type=h:width=80:g=4,"
            "equalizer=f=9000:width_type=h:width=2000:g=3,"
            "acompressor=threshold=-18dB:ratio=3:attack=5:release=50"
        ),
        final_wav,
    ], check=True)
    os.remove(raw_mp3)

async def main():
    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    today = datetime.datetime.now(ist).date().isoformat()
    out_dir = os.path.join("news", today)
    os.makedirs(out_dir, exist_ok=True)

    headlines = fetch_top_headlines()
    script = generate_hinglish_script(headlines)

    audio_url = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO_NAME}/main/news/{today}/audio.wav"
    with open(os.path.join(out_dir, "script.txt"), "w", encoding="utf-8") as f:
        f.write(f"AUDIO_URL: {audio_url}\n\n{script}")

    await generate_audio(script, out_dir)
    print(f"Generated daily reel files on {today}")

if __name__ == "__main__":
    asyncio.run(main())
