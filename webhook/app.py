from flask import Flask, request

app = Flask(__name__)
seen = set()
messages = []

@app.post("/webhook")
def webhook():
	data = request.get_json()
	if data["id"] in seen:
		print("Повтор, пропускаю:", data["id"])
		return "", 200
	seen.add(data["id"])
	messages.append(data)
	print("Отримав:", data)
	return "", 200

@app.get("/messages")
def get_messages():
	after = int(request.args.get("after", 0))
	return [m for m in messages if m["id"] > after]

app.run(host="127.0.0.1", port=5000)
