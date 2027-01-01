"""Temporary: can GitHub Actions read YouTube channel feeds? Changes nothing."""
from . import sources
import feedparser
IDS = {"Chris Stuckmann": "UCCqEeDAUf4Mg0GgEN658tkA", "Jeremy Jahns": "UC7v3-2K1N84V67IF-WTRG-Q"}
HANDLES = ["ChrisStuckmann", "JeremyJahns"]
with sources.make_client() as c:
    for n, i in IDS.items():
        r = c.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={i}")
        print("FEED", n, r.status_code, len(r.text))
        for e in feedparser.parse(r.text).entries:
            print("  VIDEO", e.get("published"), "|", e.title, "|", e.link, "|", " ".join(e.get("summary", "").split())[:220])
    for h in HANDLES:
        r = c.get(f"https://www.youtube.com/@{h}")
        print("PAGE", h, r.status_code, sources._feed_links(r.text, str(r.url)))
