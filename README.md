# ✂️ SnapLink — URL Shortener

A full-stack URL shortener web app built with Python (Flask) and SQLite. Features a modern dark-theme single-page dashboard with analytics, QR code generation, one-time links, and more.

---

## 🌐 Live Demo

> Add your hosted URL here after deployment (e.g. `https://snaplink.onrender.com`)

---

## ✨ Features

- **Shorten URLs** — paste any long URL and get a short 6-character code
- **Custom Alias** — choose your own short code (e.g. `short/mylink`)
- **One-Time Links** — link self-destructs after the first click
- **7-Day Links** — link expires automatically after 7 days
- **QR Code** — generate and download a QR code for every short link
- **Click Tracking** — tracks how many times each link was clicked
- **Analytics Dashboard** — bar chart showing clicks per link
- **Export CSV** — download your link stats as a CSV file
- **Copy to Clipboard** — one-click copy with visual feedback
- **Delete Links** — remove any link from the dashboard
- **Single-Page App** — everything on one clean dark-theme dashboard

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Database | SQLite (via Python's built-in `sqlite3`) |
| Frontend | HTML, Tailwind CSS (CDN), Vanilla JavaScript |
| Charts | Chart.js (CDN) |
| QR Codes | qrcode + Pillow |
| Font | Inter (Google Fonts) |
| Hosting | Render / Railway (free tier) |

---

## 📁 Project Structure

```
url-shortener/
├── app.py              # Flask routes and app logic
├── database.py         # SQLite database functions
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Single-page dashboard (HTML + JS)
├── static/
│   └── style.css       # Custom CSS styles
└── urls.db             # SQLite database (auto-created on first run)
```

---

## 🚀 Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/url-shortener.git
cd url-shortener
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
```
http://localhost:5000
```

---

## ☁️ Deploy on Render (Free)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/url-shortener.git
git push -u origin main
```

### Step 2 — Create a Render account
Go to [render.com](https://render.com) and sign up for free.

### Step 3 — Create a new Web Service
- Click **New → Web Service**
- Connect your GitHub repository
- Fill in these settings:

| Setting | Value |
|---|---|
| **Environment** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |

### Step 4 — Deploy
Click **Create Web Service** — Render will build and deploy automatically.
Your live URL will be something like `https://snaplink.onrender.com`

---

## ☁️ Deploy on Railway (Alternative)

1. Go to [railway.app](https://railway.app) and sign up
2. Click **New Project → Deploy from GitHub repo**
3. Select your repository
4. Railway auto-detects Flask and deploys it
5. Go to **Settings → Domains** to get your live URL

---

## 📸 Screenshots

> Add screenshots of your app here after deployment

---

## 🔧 How It Works

```
User pastes long URL
        ↓
Chooses link type (One-Time or 7-Day)
        ↓
Flask generates a random 6-character code
        ↓
Saves { code, long_url, type, expiry } to SQLite
        ↓
Returns short URL → http://yoursite.com/ab3x9f

When someone visits the short URL:
        ↓
Flask looks up the code in the database
        ↓
Checks if expired or one-time
        ↓
Increments click counter
        ↓
Redirects to original URL
```

---

## 🗄️ Database Schema

```sql
CREATE TABLE urls (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    short_code  TEXT UNIQUE NOT NULL,
    long_url    TEXT NOT NULL,
    clicks      INTEGER DEFAULT 0,
    one_time    INTEGER DEFAULT 0,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at  TIMESTAMP NOT NULL
);
```

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- LinkedIn: [your-linkedin](https://linkedin.com/in/your-linkedin)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).