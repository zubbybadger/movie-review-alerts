from . import sources
with sources.make_client() as c:
    for u in ["https://www.austinchronicle.com/screens/reviews/","https://www.austinchronicle.com/screens/reviews/feed/"]:
        r=c.get(u); print("OK",u,r.status_code,len(r.text),r.headers.get("content-type"))
        if r.status_code==200:
            e=sources._entries_from_feed(r.text) if sources._looks_like_feed(r) else sources._entries_from_page(r.text,u)
            print("V feeds",sources._feed_links(r.text,u))
            for x in [x for x in e if "review" in (x[0]+x[1]).lower()][:25]: print("V ",x[1][:90].replace("\n"," "),"|",x[0])
