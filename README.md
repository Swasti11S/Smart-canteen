# 🍽️ Smart Canteen – Token Booking System

A full-stack canteen management web app built with **Flask** and **SQLite**. Students can pre-book meals and receive auto-generated tokens; canteen admins manage the menu and update order statuses in real time.

---

## ✨ Features

| Role | Capabilities |
|---|---|
| **Student** | Register · Login · Browse today's menu · Place orders · View token history · Live token status board |
| **Admin** | Login · Dashboard with daily stats · Add / Edit / Delete menu items · View all orders · Update order status (Waiting → Preparing → Ready → Collected) |

- 🎟️ Auto-incrementing daily token numbers
- 📡 Live token status board (auto-refreshes every 5 s)
- 💾 SQLite backend with `CHECK` constraints and `created_at` timestamps
- 🔁 RESTful API with proper HTTP verbs (`GET`, `POST`, `PATCH`)
- 📱 Responsive UI — works on mobile and desktop

---

## 🗂️ Project Structure

```
smart-canteen/
├── app.py              # Flask application & REST API
├── create_db.py        # DB initialisation + seed data script
├── canteen.db          # SQLite database (auto-created)
├── requirements.txt
├── templates/
│   └── canteen-system.html   # Single-page frontend (HTML + CSS + JS)
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/smart-canteen.git
cd smart-canteen
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialise the database

```bash
python create_db.py
```

This creates `canteen.db` and seeds it with 6 sample menu items.

### 5. Run the server

```bash
python app.py
```

Open **http://localhost:5000** in your browser.

---

## 🔑 Default Credentials

| Role | Username / Email | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Student | *(register a new account)* | — |

---

## 🌐 API Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/menu` | List all menu items |
| `POST` | `/menu` | Add a menu item |
| `POST` | `/order` | Place an order → returns token number |
| `GET` | `/orders` | List all orders (admin) |
| `PATCH` | `/orders/<id>/status` | Update an order's status |

### Example: Place an order

```bash
curl -X POST http://localhost:5000/order \
  -H "Content-Type: application/json" \
  -d '{"student": "Arjun", "item": "Veg Thali", "qty": 2}'
```

```json
{ "token": 7, "status": "Waiting" }
```

### Example: Update order status

```bash
curl -X PATCH http://localhost:5000/orders/7/status \
  -H "Content-Type: application/json" \
  -d '{"status": "Ready"}'
```

---

## 🛠️ Tech Stack

- **Backend** — Python 3, Flask
- **Database** — SQLite (via Python's built-in `sqlite3`)
- **Frontend** — Vanilla HTML · CSS · JavaScript (no frameworks)
- **Fonts** — Google Fonts (Syne, DM Sans)

---

## 📌 Possible Improvements

- [ ] JWT-based authentication for the API
- [ ] Daily token counter that resets at midnight
- [ ] Email / SMS notification when order is Ready
- [ ] Export orders to CSV
- [ ] Deploy on Railway / Render

---

## 📄 License

MIT © 2025
