from flask import Flask, request

app = Flask(__name__)

@app.post("/webhook")
def webhook():
	data = request.get_json()
	print("Отримав", data)
	return "", 200

app.run(host="127.0.0.1", port=5000)
