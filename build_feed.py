import json, os, subprocess, email.utils, datetime, html
BASE="https://raw.githubusercontent.com/HyukjeHong/english-audio/main"
eps=json.load(open("episodes.json"))
items=[]
for e in sorted(eps,key=lambda x:x["date"],reverse=True):
    p="audio/"+e["file"]; size=os.path.getsize(p)
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode())
    d=datetime.datetime.fromisoformat(e["date"])
    items.append(f"""<item><title>{html.escape(e['title'])}</title><description>{html.escape(e['desc'])}</description>
<enclosure url="{BASE}/{p}" length="{size}" type="audio/mpeg"/><guid isPermaLink="false">{e['file']}</guid>
<pubDate>{email.utils.format_datetime(d)}</pubDate><itunes:duration>{int(dur)}</itunes:duration></item>""")
open("feed.xml","w").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"><channel>
<title>오야지 영어</title><link>{BASE}/</link><language>ko</language>
<description>오야지 전용 영어 듣기·문법 오디오</description><itunes:block>Yes</itunes:block>
{chr(10).join(items)}
</channel></rss>""")
print("items",len(items))
