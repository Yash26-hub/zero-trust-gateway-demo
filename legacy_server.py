from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/data")
def get_data():
	return jsonify({
		"message": "This is SECRET legacy data.",
		"warning": "No authentication, no encryption, no MFA."
	})

if __name__ == "__main__":
	print("Legacy server running on http://localhost:5001")
	app.run(port=5001)

	