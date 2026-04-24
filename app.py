from flask import Flask, request, jsonify, render_template
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "canteen.db")


# ── DB HELPER ──────────────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ── ROUTES ────────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    return render_template("canteen-system.html")


# Place an order
@app.route("/order", methods=["POST"])
def place_order():
    data = request.get_json(force=True)

    student = data.get("student", "").strip()
    item    = data.get("item", "").strip()
    qty     = data.get("qty", 1)

    if not student or not item or int(qty) < 1:
        return jsonify({"error": "Invalid order data"}), 400

    conn = get_db()

    # Auto-increment token (sequential, restarts each day handled in frontend)
    token = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0] + 1

    conn.execute(
        "INSERT INTO orders (student, item, qty, token, status) VALUES (?, ?, ?, ?, ?)",
        (student, item, int(qty), token, "Waiting"),
    )
    conn.commit()
    conn.close()

    return jsonify({"token": token, "status": "Waiting"}), 201


# Fetch all orders (admin view)
@app.route("/orders", methods=["GET"])
def get_orders():
    conn = get_db()
    rows = conn.execute("SELECT * FROM orders ORDER BY token DESC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


# Update order status (admin action)
@app.route("/orders/<int:order_id>/status", methods=["PATCH"])
def update_order_status(order_id):
    data   = request.get_json(force=True)
    status = data.get("status", "").strip()

    valid_statuses = {"Waiting", "Preparing", "Ready", "Collected"}
    if status not in valid_statuses:
        return jsonify({"error": f"Status must be one of {sorted(valid_statuses)}"}), 400

    conn = get_db()
    result = conn.execute(
        "UPDATE orders SET status = ? WHERE id = ?", (status, order_id)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return jsonify({"error": "Order not found"}), 404

    return jsonify({"id": order_id, "status": status})


# Fetch menu items
@app.route("/menu", methods=["GET"])
def get_menu():
    conn = get_db()
    rows = conn.execute("SELECT * FROM menu ORDER BY id").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


# Add a menu item (admin)
@app.route("/menu", methods=["POST"])
def add_menu_item():
    data  = request.get_json(force=True)
    item  = data.get("item", "").strip()
    price = data.get("price")
    qty   = data.get("qty")

    if not item or price is None or qty is None:
        return jsonify({"error": "item, price, and qty are required"}), 400

    conn = get_db()
    cur = conn.execute(
        "INSERT INTO menu (item, price, qty) VALUES (?, ?, ?)",
        (item, int(price), int(qty)),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()

    return jsonify({"id": new_id, "item": item, "price": price, "qty": qty}), 201


# Edit a menu item (admin)
@app.route("/menu/<int:item_id>", methods=["PUT"])
def update_menu_item(item_id):
    data  = request.get_json(force=True)
    item  = data.get("item", "").strip()
    price = data.get("price")
    qty   = data.get("qty")

    if not item or price is None or qty is None:
        return jsonify({"error": "item, price, and qty are required"}), 400

    conn = get_db()
    result = conn.execute(
        "UPDATE menu SET item=?, price=?, qty=? WHERE id=?",
        (item, int(price), int(qty), item_id)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return jsonify({"error": "Menu item not found"}), 404

    return jsonify({"id": item_id, "item": item, "price": price, "qty": qty})


# Delete a menu item (admin)
@app.route("/menu/<int:item_id>", methods=["DELETE"])
def delete_menu_item(item_id):
    conn = get_db()
    result = conn.execute("DELETE FROM menu WHERE id=?", (item_id,))
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return jsonify({"error": "Menu item not found"}), 404

    return jsonify({"deleted": item_id})


# ── ENTRY POINT ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
