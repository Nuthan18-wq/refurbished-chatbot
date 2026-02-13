from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# -------------------------------
# Product Database (Sample Data)
# -------------------------------

products = {
    "phone": [
        {"name": "iPhone 12", "price": 35000, "grade": "A"},
        {"name": "Samsung Galaxy S21 FE", "price": 32000, "grade": "A"},
        {"name": "OnePlus 9", "price": 28000, "grade": "B"},
    ],
    "laptop": [
        {"name": "Dell Latitude 5420", "price": 40000, "grade": "A"},
        {"name": "HP EliteBook 840 G7", "price": 38000, "grade": "A"},
        {"name": "Lenovo ThinkPad X1 Carbon", "price": 42000, "grade": "A"},
    ],
    "tablet": [
        {"name": "iPad 9th Gen", "price": 25000, "grade": "A"},
        {"name": "Samsung Galaxy Tab S7", "price": 27000, "grade": "A"},
    ],
    "watch": [
        {"name": "Apple Watch Series 7", "price": 22000, "grade": "A"},
        {"name": "Samsung Galaxy Watch 5", "price": 18000, "grade": "A"},
    ],
    "tv": [
        {"name": "Samsung 43\" Smart TV", "price": 24000, "grade": "A"},
        {"name": "LG 50\" 4K UHD TV", "price": 30000, "grade": "A"},
    ],
    "headphone": [
        {"name": "Sony WH-1000XM4", "price": 19000, "grade": "A"},
        {"name": "Bose QC45", "price": 21000, "grade": "A"},
    ]
}

# -------------------------------
# Home Route
# -------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# Chat Route
# -------------------------------

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").lower()

    # Greeting
    if any(word in user_message for word in ["hi", "hello", "hey"]):
        return jsonify({
            "response": "👋 Welcome to Refurbished Electronics Store! Ask me about phones, laptops, tablets, watches, TVs or headphones."
        })

    # Price filtering (basic example)
    budget = None
    for word in user_message.split():
        if word.isdigit():
            budget = int(word)

    # Category detection
    for category in products:
        if category in user_message:
            filtered_products = products[category]

            # Apply budget filter if user mentioned price
            if budget:
                filtered_products = [
                    p for p in filtered_products if p["price"] <= budget
                ]

            if not filtered_products:
                return jsonify({
                    "response": f"❌ No {category}s available within your budget."
                })

            response_text = ""
            for p in filtered_products:
                response_text += (
                    f"{p['name']} – ₹{p['price']} – Grade {p['grade']} – 6 Months Warranty\n"
                )

            return jsonify({"response": response_text})

    # Default fallback
    return jsonify({
        "response": "❓ Please ask about refurbished phones, laptops, tablets, watches, TVs or headphones."
    })


# -------------------------------
# Run App
# -------------------------------

if __name__ == "__main__":
    app.run(debug=True)

