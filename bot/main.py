import re, feedparser
from concurrent.futures import ThreadPoolExecutor
from . import sources
G = {
"Alachia Queen":["c/alachia"],
"We're Watching What":["channel/UCxLVH-X6AirCyeCw3N2IW3g","thedhk"],
"Andrew Parker":["@andrewparkeratthemovies"],
"Elliott Collins":["MovieFiles"],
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

C = {'Jeremy Jahns': 'UC7v3-2K1N84V67IF-WTRG-Q', 'Fish Jelly Film Reviews': 'UChVV6ezEYnPv9XaLZtUlZdw', 'Sean Chandler Talks About': 'UCQxTL5uhg3jYRakna8CvJ5g', 'Cody Leach': 'UCcrkZ_zDZPRwDj--qoxm9cw', 'Austin Burke': 'UCqGjEbwn6wGz1QYCtKV2yig', "Rachel's Reviews (Rachel Wagner)": 'UC6ltQGirXiCPRtiHmjy8rHQ', 'Perri Nemiroff': 'UCfAbP-5o1PfYwbUqdX-ay1w', 'Double Toasted': 'UCp4cuWZKxR5ZNbcWrP1DozA', 'Beyond The Trailer': 'UCAXR2zenCwvRIyQd9ydtfaA', 'Film Threat': 'UCTRVvNebe--lFOjVBKU6GFQ', 'Adam Does Movies': 'UCmuP70--NYoqgyo3N0ZwDCA', "Kermode and Mayo's Take": 'UCErmMCK1sHF-kCtyHpuSXtQ', '3C Films': 'UCkFbAywlXz4W0BCle2eFyUw', 'John Campea': 'UCYyDbdaja1UDNdFSwUrYVGA', 'See It or Skip It': 'UCGWDGMuWeng-tctRbgrQwYg', 'Channel Awesome': 'UCiH828EtgQjTyNIMH6YiOSw', 'Sucharita Tyagi': 'UCUKMwyc8Rz8Blh8E2y8caXg', 'Reel James': 'UC5YNyxGZfPMiKPcviMlOkeA', 'The Movie Couple': 'UCaMqwFfNvaTUAZs0ElFuiPg', 'Nestor Cine': 'UCgZxH5cl_o4iFQRF1CLD9yA', 'Just My Opinion Reviews (Brandon Avery)': 'UCDAkAbi2tibM15i-zN_tU2g', 'Zach Pope': 'UCijvgktEbDs79vIrUEOqm7A', 'Deep Dive Movie Reviews': 'UCqRFRxmLQmdrdn-57MPmsTg', 'Fuera de Foco': 'UCtvu0f5wRLBRYISBw_3NDsg', 'Syntell': 'UCTgYcHW-FS7-bKXjTOc0ZXg', 'spookyastronauts': 'UCc98I_anDmaYOQzU6tcfklw', 'Movies And Munchies': 'UCQhHCq1Xyj3pVEx1ebf49HQ', 'CineXpress': 'UCeuVLVR8ZUZcg74jphom64g', 'The MontyVerse': 'UC6rd9ukQBgUmitCbL92ooHw', 'EskimoTV': 'UCuV3w9n6qGdxq9KSvRjJtJQ', "Tait's Take": 'UCldI9ZDAxb5DiJ95JV7561A', 'The Movie Podcast': 'UCOj6U0RSKCsZIat7NAvKBeQ', 'The Wandering Screen': 'UC_JKmf0kCRfwANyGvoqc5nw', 'Gotham Geek Girl': 'UCaxG3CXWj-9t8CasqITmqJw', "Eric Goldman's Cultured Pop": 'UCj9qgtnGQ01FQIKBJu4xS5Q', 'The Flick Pick': 'UCTD8DtdOyVQ8XqADuixvH_g', 'LadyJenevia': 'UCFVRMQwqk-B7yVJMDR6pq4g', 'Flickering Myth': 'UCXmRiMxGbQNdGZxNus5NpBw', 'Team JVS (JVS Media and Productions)': 'UCNRY95EJXYBNK9KaouJ5nsg', 'Big Gold Belt Media': 'UC0nZBYWzlM6CAMI0QX4DcmQ'}
def hits(kv):
    with sources.make_client() as c:
        r=c.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={kv[1]}")
    es=feedparser.parse(r.text).entries
    o=[f"V {kv[0]} {r.status_code} {len(es)} oldest {es[-1].published[:10] if es else None}"]
    for e in es:
        if re.search(r"pendulum|artificial", e.title+" "+e.get("summary","")[:3000], re.I) : o.append(f"V    {e.published[:16]} {e.title} | {e.link} | "+" ".join(e.get("summary","").split())[:200])
    return o
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(hits, C.items()): print("\n".join(o))
