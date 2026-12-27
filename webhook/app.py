from flask import Flask, request

app = Flask(__name__)
seen = set()

@app.post("/webhook")
def webhook():
	data = request.get_json()
	if data["id"] in seen:
		print("Повтор, пропускаю:", data["id"])
		return "", 200
	seen.add(data["id"])
	print("Отримав:", data)
	return "", 200
app.run(host="127.0.0.1", port=5000)
