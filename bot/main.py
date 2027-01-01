import re, feedparser
from concurrent.futures import ThreadPoolExecutor
from . import sources
G = {
"Double Toasted":["DoubleToasted_","doubletoastedinterviews5413"],
"Elliott Collins":["elliott_collins","TheElliottCollins","ElliottCollinsMovies","ElliottCollins1","elliottcollinstv","ElliottCollinsReviews"],
"Andrew Parker":["AndrewParkerFilm","AndrewParkerReviews","aparker","AndrewJParker","TheGateCA","thegateca","andrewparkermovies"],
"We're Watching What":["WereWatchingWhat_","WeAreWatchingWhat","WWWpodcast","werewatchingwhatpodcast","WereWatchingWhatPodcast","TheDailyDee"],
"Just My Opinion":["JustMyOpinion_","JustMyOpinionMovieReviews","justmyopinionreviews1","JMOReviews","justmyopinionbrandonavery","JustMyOpinionBA","BrandonAveryReviews"],
"CineXpress":["CineXpressTV","CineXpressOficial","CineXpress_","cinexpresstv","CineXpressMX","cinexpressmx","CineXpressYT","CineXpresss"],
"Cultured Pop":["EricGoldman","ericgoldman","CulturedPopPodcast","culturedpop_","CulturedPopwithEricGoldman","ericsculturedpop","TheEricGoldman"],
"Alachia Queen":["AlachiaQueenReviews","alachiaqueen1","AlachiaQueenTV","QueenAlachia","TheAlachiaQueen","alachia_queen","AlachiaQueen_"],
"JVS":["JVSMediaProductions","JVSMediaAndProductions","TeamJVS","teamjvs","JVSMedia_","JVSMediaProd","JVSProductions"],
}
def look(n):
    out=[]; seen=set()
    with sources.make_client() as c:
        for h in G[n]:
            try: r=c.get(f"https://www.youtube.com/@{h}")
            except Exception as e: out.append(f"NO {n} @{h} {e}"); continue
            m=re.search(r"channel_id=(UC[\w-]{22})", r.text)
            if r.status_code!=200 or not m: out.append(f"NO {n} @{h} {r.status_code}"); continue
            i=m[1]
            if i in seen: continue
            seen.add(i)
            f=c.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={i}")
            p=feedparser.parse(f.text)
            subs=re.search(r'"content":"([\d.]+[KM]?) subscribers', r.text)
            out.append(f"OK {n} @{h} {i} | {p.feed.get('title')} | {subs[1] if subs else '?'} | feed {f.status_code} | " + " / ".join(f"{e.get('published','')[:10]} {e.title[:60]}" for e in p.entries[:3]))
    return out
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(look, G): print("\n".join(o))
