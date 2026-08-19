from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/inventory")
def inventory():
    return jsonify({
        "product_id": "LAP001",
        "product_name": "Laptop",
        "quantity": 25
    })


if __name__ == "__main__":
    app.run(port=9999)
