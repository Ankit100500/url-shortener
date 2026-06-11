# ✂️ SnapLink — URL Shortener

A modern, full-stack URL shortener web app built with Python (Flask) and a fully client-side experience powered by browser `localStorage`. Features a sleek dark-theme single-page dashboard with analytics, one-time links, 7-day expiry links, click tracking, and more — with zero database required.

---

## 🌐 Live Demo

> **[https://url-shortener-sy5g.onrender.com](https://url-shortener-sy5g.onrender.com)**

---

## ✨ Features

- **Shorten URLs** — paste any long URL and get a short 6-character code instantly
- **Custom Alias** — choose your own short code (e.g. `short/mylink`)
- **One-Time Links** — link self-destructs after the very first click
- **7-Day Links** — link expires automatically after 7 days
- **Private Storage** — all links saved in your browser's `localStorage`, completely invisible to others
- **Click Tracking** — tracks how many times each of your links was clicked
- **Analytics Dashboard** — bar chart showing clicks per link
- **3 Metric Cards** — Total Links, Total Clicks, Top Link
- **Export CSV** — download your link stats as a CSV file instantly
- **Copy to Clipboard** — one-click copy with visual feedback
- **Delete Links** — remove any link from your dashboard
- **Clear All** — wipe your entire link history in one click
- **Single-Page App** — everything on one clean, dark-theme dashboard
- **Live URL Validation** — real-time input validation as you type

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Frontend | HTML, Tailwind CSS (CDN), Vanilla JavaScript |
| Storage | Browser `localStorage` (no database needed) |
| Charts | Chart.js (CDN) |
| Font | Inter (Google Fonts) |
| Hosting | Render (free tier) |

---

## 📁 Project Structure

```
url-shortener/
├── app.py              # Flask app — serves the single HTML page
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Complete single-page dashboard (HTML + JS)
├── static/
│   └── style.css       # Custom CSS styles
└── README.md
```

---

## 🚀 Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/Ankit100500/url-shortener.git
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

## 🔧 How It Works

```
User pastes long URL
        ↓
Chooses link type (One-Time or 7-Day)
        ↓
JavaScript generates a random 6-character code
        ↓
Saves { code, longUrl, type, clicks, expiry }
to browser localStorage
        ↓
Returns short URL → http://yoursite.com/ab3x9f

When someone visits the short URL:
        ↓
JavaScript reads the code from window.location
        ↓
Looks it up in localStorage
        ↓
Checks if expired or one-time
        ↓
Increments click counter in localStorage
        ↓
Redirects to original URL instantly
```

---

## 🔒 Privacy

All your link data is stored **only in your browser** using `localStorage`. No data is sent to any server or database. Other people opening the website on their own devices cannot see your links.

---

## ☁️ Deploy on Render (Free)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "initial commit"
git branch -M main
git remote add origin https://github.com/Ankit100500/url-shortener.git
git push -u origin main
```

### Step 2 — Create a Render Web Service
- Go to [render.com](https://render.com) and sign up with GitHub
- Click **New → Web Service**
- Connect your `url-shortener` repository
- Use these settings:

| Setting | Value |
|---|---|
| **Environment** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Instance Type** | Free |

- Click **Deploy Web Service**

---

## 👨‍💻 Author

**Ankit Gupta**
- GitHub: [@Ankit100500](https://github.com/Ankit100500)
- LinkedIn: [Ankit Gupta](https://www.linkedin.com/in/ankit-gupta-3a6a69303/)
- Email: ankit361gupta@gmail.com

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).