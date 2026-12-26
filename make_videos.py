"""Writes videos.json from the channel's public YouTube feed. Standard library only. On any problem it leaves the old file alone."""
import json, sys, urllib.request, xml.etree.ElementTree as ET
CHANNEL = "UCK_Z6OVmODthQzE6zg4l-Cg"
N = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015"}
def parse(xml):
    out = [(e.findtext("a:published", "", N), e.findtext("y:videoId", "", N), " ".join(e.findtext("a:title", "", N).split())[:120]) for e in ET.fromstring(xml).findall("a:entry", N)]
    return [[i, t] for _, i, t in sorted(out, reverse=True) if len(i) == 11 and t][:12]
if __name__ == "__main__":
    xml = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else urllib.request.urlopen("https://www.youtube.com/feeds/videos.xml?channel_id=" + CHANNEL, timeout=30).read()
    v = parse(xml)
    if not v: sys.exit("no videos in the feed; videos.json left as it was")
    open("videos.json", "w").write(json.dumps({"v": 1, "videos": v}, separators=(",", ":"), ensure_ascii=False)); print(len(v), "videos, newest:", v[0][1])
