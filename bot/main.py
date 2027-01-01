import re, feedparser
from concurrent.futures import ThreadPoolExecutor
from . import sources
G = {
"Just My Opinion":["@justmyopinion84"],
"Alachia Queen":["c/AlachiaQueen","user/AlachiaQueen","user/alachiaqueen1","@alachiaqueenmovies"],
"Elliott Collins":["c/ElliottCollins","user/ElliottCollins","@ElliotCollins","@elliottcollins2","@ElliottCollinsMovieReviews"],
"We're Watching What":["c/WereWatchingWhat","user/WereWatchingWhat","@werewatchingwhat1","@WereWatchingWhatShow","@WereWatchingWhatReviews"],
"CineXpress":["c/CineXpress","user/CineXpress","user/cinexpresstv","@CineXpressPR","@cinexpresspr","@cinexpressrd","@cinexpressUSA"],
"Andrew Parker":["c/AndrewParker","user/AndrewParker","user/thegateca","c/TheGATE"],
"Eskimo":["@EskimoTV","c/EskimoTV","user/EskimoTV","@eskimotvreviews"],
}
def look(n):
    out=[]; seen=set()
    with sources.make_client() as c:
        for h in G[n]:
            try: r=c.get(f"https://www.youtube.com/{h}")
            except Exception as e: out.append(f"NO {n} {h} {e}"); continue
            m=re.search(r"channel_id=(UC[\w-]{22})", r.text)
            if r.status_code!=200 or not m: out.append(f"NO {n} {h} {r.status_code}"); continue
            i=m[1]
            if i in seen: continue
            seen.add(i)
            f=c.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={i}")
            p=feedparser.parse(f.text)
            subs=re.search(r'"content":"([\d.]+[KM]?) subscribers', r.text)
            out.append(f"OK {n} {h} {i} | {p.feed.get('title')} | {subs[1] if subs else '?'} | feed {f.status_code} | " + " / ".join(f"{e.get('published','')[:10]} {e.title[:60]}" for e in p.entries[:6]))
    return out
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(look, G): print("\n".join(o))
