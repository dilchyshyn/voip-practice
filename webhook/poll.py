import json, time, urllib.request

last_id = 0

while True:
	url = f"http://127.0.0.1:5000/messages?after={last_id}"
	new = json.load(urllib.request.urlopen(url))
	for m in new:
		print("Нове:", m)
		last_id = m["id"]
	if not new:
		print("нічого нового")
	time.sleep(5)
