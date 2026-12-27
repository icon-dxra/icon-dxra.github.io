import json, os, urllib.request, urllib.error
TOKEN=os.environ["DISCORD_BOT_TOKEN"]
CHANNEL="1582417513675882587"
url=f"https://discord.com/api/v10/channels/{CHANNEL}/messages?limit=100"
req=urllib.request.Request(url,headers={"Authorization":f"Bot {TOKEN}","User-Agent":"IDR-Announcement-Sync/1.0"})
with urllib.request.urlopen(req,timeout=30) as response:
    messages=json.load(response)
items=[]
for m in messages:
    author=m.get("author",{}).get("global_name") or m.get("author",{}).get("username") or "ICON DXRA"
    items.append({
      "id":m.get("id"),"author":author,"content":m.get("content",""),
      "timestamp":m.get("timestamp"),"url":f"https://discord.com/channels/1276842123106455604/{CHANNEL}/{m.get('id')}",
      "attachments":[{"url":a.get("url"),"filename":a.get("filename"),"content_type":a.get("content_type")} for a in m.get("attachments",[])],
      "embeds":[{"title":e.get("title"),"description":e.get("description"),"url":e.get("url")} for e in m.get("embeds",[])]
    })
with open("announcements.json","w",encoding="utf-8") as f:
    json.dump(items,f,ensure_ascii=False,indent=2)
