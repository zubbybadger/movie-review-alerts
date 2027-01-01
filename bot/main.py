import re, feedparser
from concurrent.futures import ThreadPoolExecutor
from . import sources
G = {
"Fish Jelly Film Reviews":["fishjellyfilmreviews","fishjellyfilms","FishJelly"],
"Sean Chandler":["SeanChandlerTalksAbout","SeanChandler"],
"Cody Leach":["CodyLeach","CodyLeachYT"],
"Austin Burke":["AustinBurke","TheAustinBurke"],
"Rachel Wagner":["rachelwagner","RachelsReviews","rachelsreviews"],
"Elliott Collins":["ElliottCollins","elliottcollinsreviews"],
"Perri Nemiroff":["PerriNemiroff","pnemiroff"],
"Double Toasted":["DoubleToasted","doubletoasted"],
"Beyond the Trailer":["beyondthetrailer","BeyondTheTrailer"],
"Film Threat":["FilmThreat","filmthreat"],
"Adam Does Movies":["AdamDoesMovies"],
"Kermode and Mayo":["KermodeandMayosTake","kermodeandmayo","KermodeMayo"],
"3C Films":["3CFilms","3cfilms"],
"John Campea":["JohnCampea","TheJohnCampeaShow"],
"See it or Skip it":["SeeItOrSkipIt","seeitorskipitreviews"],
"Andrew Parker":["AndrewParker","TheGATE","andrewjparker"],
"Channel Awesome":["ChannelAwesome"],
"We're Watching What":["WereWatchingWhat","werewatchingwhat"],
"Sucharita Tyagi":["SucharitaTyagi","sucharitatyagi"],
"Reel James":["ReelJames","TheReelJames"],
"The Movie Couple":["TheMovieCouple","themoviecouple"],
"Nestor Cine":["NestorCine","nestorcine"],
"Just My Opinion":["JustMyOpinion","JustMyOpinionReviews","BrandonAvery"],
"Zach Pope":["ZachPope","ZachPopeReviews"],
"Deep Dive Movie Reviews":["DeepDiveMovieReviews","deepdivemoviereviews"],
"Fuera de Foco":["FueradeFoco","fueradefoco"],
"Syntell":["Syntell","syntell"],
"spookyastronauts":["spookyastronauts"],
"Movies and Munchies":["MoviesandMunchies","moviesandmunchies"],
"CineXpress":["CineXpress","cinexpress"],
"The MontyVerse":["TheMontyVerse","themontyverse"],
"EskimoTV":["EskimoTV","eskimotv"],
"Tait's Take":["TaitsTake","taitstake"],
"The Movie Podcast":["TheMoviePodcast","themoviepodcast"],
"The Wandering Screen":["TheWanderingScreen","thewanderingscreen"],
"Gotham Geek Girl":["GothamGeekGirl","gothamgeekgirl"],
"Eric Goldman's Cultured Pop":["CulturedPop","EricGoldmansCulturedPop","ericgoldmanculturedpop"],
"The Flick Pick":["TheFlickPick","theflickpick"],
"Alachia Queen":["AlachiaQueen","alachiaqueen"],
"LadyJenevia":["LadyJenevia","ladyjenevia"],
"Flickering Myth":["FlickeringMyth","flickeringmyth"],
"JVS Media and Productions":["JVSMedia","JVSMediaandProductions","jvsmediaproductions"],
"Big Gold Belt Media":["BigGoldBeltMedia","biggoldbeltmedia","BigGoldBelt"],
"Jeremy Jahns":["JeremyJahns"],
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
