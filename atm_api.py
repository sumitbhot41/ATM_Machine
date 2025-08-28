from flask import Flask, request, jsonify
from atm_handlers import handle_check_balance, handle_deposit, handle_withdraw

app = Flask(__name__)

# initial values
pin = "1234"
balance = 5000

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if not data or "pin" not in data:
        return jsonify({"error": "PIN required"}), 400

    if data["pin"] == pin:
        return jsonify({"message": "✅ Login Successful!"}), 200
    else:
        return jsonify({"error": "❌ Invalid PIN"}), 401


@app.route("/balance", methods=["GET"])
def balance_check():
    global balance
    bal = handle_check_balance(balance)
    return jsonify({"balance": bal})


@app.route("/deposit", methods=["POST"])
def deposit():
    global balance
    data = request.json
    amount = data.get("amount", 0)
    try:
        balance = handle_deposit(balance, float(amount))
        return jsonify({"message": "Deposit successful", "new_balance": balance})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/withdraw", methods=["POST"])
def withdraw():
    global balance
    data = request.json
    amount = data.get("amount", 0)
    try:
        balance = handle_withdraw(balance, float(amount))
        return jsonify({"message": "Withdraw successful", "remaining_balance": balance})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)

