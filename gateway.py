from flask import Flask, request, jsonify 
import requests

app = Flask(__name__)

VALID_USERS = {
	"alice-secret-token": "Alice"
}

@app.route("/legacy-data")
def gateway_access():
	token = request.headers.get("Authorization", ""). replace("Bearer " , "")
	
	if token not in VALID_USERS:
		return jsonify({"error": "ACCESS DENIED - identity not verified"}), 401

	legacy_response = requests.get("http://localhost:5001/data").json()
	return jsonify ({
		"verified_user": VALID_USERS[token],
		"legacy_response": legacy_response
	})
if __name__ == "__main__":
	print("Gateway running on http://localhost:5000")
	app.run(port=5000)