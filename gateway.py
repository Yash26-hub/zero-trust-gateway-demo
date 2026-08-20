from flask import Flask, request, jsonify 
import requests

app = Flask(__name__)

VALID_USERS = {
	"alice-secret-token": "Alice"
}

@app.route("/legacy-data-trust")
def gateway_access_trust_score():
	token = request.headers.get("Authorization", ""). replace("Bearer " , "")
	
	if token not in VALID_USERS:
		return jsonify({"error": "ACCESS DENIED - identity not verified"}), 401

	device_health = int(request.headers.get("X-Device-Health", 0))
	context_score = int(request.headers.get("X-Context-Score", 0))
	risk_score = int(request.headers.get("X-Risk-Score", 0))
	
	identity_weight = 0.4
	device_weight = 0.3
	context_weight = 0.3
	identity_score = 100

	trust_score = (identity_score * identity_weight) + (device_health * device_weight) + (context_score * context_weight) - risk_score 
	threshold = 70

	if trust_score < threshold:
		return jsonify({
			"trust_score": trust_score,
			"threshold": threshold,
			"decision": "DENIED - trust score too low"
		})
	

	legacy_response = requests.get("http://localhost:5001/data").json()
	return jsonify ({
		"verified_user": VALID_USERS[token],
		"trust_score": trust_score,
		"decision": "ALLOWED",
		"legacy_response": legacy_response
	})
if __name__ == "__main__":
	print("Gateway running on http://localhost:5000")
	app.run(port=5000)