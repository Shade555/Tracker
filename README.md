# 🔍 Request Metadata Tracker

A lightweight Flask-based application that captures and logs standard HTTP request metadata such as IP address, browser, operating system, device type, and basic device manufacturer information.

> ⚠️ **Educational Purpose Only**
> This project is intended for learning about HTTP requests, User-Agent parsing, server-side logging, and basic security testing concepts. Use responsibly and only on systems where you have permission to collect such data.

---

## ✨ Features

* 🌐 Capture client IP address
* 💻 Detect operating system and version
* 🌍 Identify web browser
* 📱 Classify device type (Desktop, Mobile, Tablet)
* 🏷️ Best-effort Android manufacturer detection
* 🕒 Log all requests with UTC timestamps
* 📄 Store logs in a local `click_logs.txt` file
* 🚀 Lightweight Flask implementation with no database required

---

## 📁 Project Structure

```
.
├── tracker.py          # Main Flask application
├── click_logs.txt      # Generated request logs
└── README.md           # Project documentation
```

---

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/request-metadata-tracker.git
cd request-metadata-tracker
```

### 2. Create a Virtual Environment (Optional)

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install flask
```

---

## 🚀 Running the Application

Start the Flask server:

```bash
python tracker.py
```

The application will run on:

```
http://localhost:3000
```

---

## 🧪 Example Logged Output

```text
Time: 2026-06-16T12:34:56.000000+00:00
IP Address: 192.168.1.10
OS: Windows 10.0
Browser: Chrome
Device Type: Desktop
Manufacturer: Unknown
User-Agent: Mozilla/5.0 (...)
----------------------------
```

---

## 🔎 How It Works

When a user visits the application:

1. Flask receives the HTTP request.
2. The server extracts the client's IP address.
3. The `User-Agent` header is analyzed using regular expressions.
4. The application determines:

   * Operating system
   * OS version
   * Browser
   * Device category
   * Android manufacturer (when detectable)
5. The information is displayed and appended to `click_logs.txt`.

---

## ⚙️ Technologies Used

* Python 3
* Flask
* Regular Expressions (`re`)
* Datetime with UTC timestamps

---

## 🔒 Privacy & Ethics

This application only logs metadata that is included in a standard HTTP request. Developers should always:

* Obtain user consent where required.
* Follow applicable privacy laws and regulations.
* Avoid collecting or storing unnecessary personal information.
* Use this project only in authorized environments.

---

## 📌 Future Improvements

* Add a web dashboard to view logs
* Store logs in SQLite or PostgreSQL
* Improve User-Agent detection with dedicated libraries
* Add geolocation lookup from IP addresses
* Export logs in CSV/JSON format
* Implement authentication for log access

---

## 📄 License

This project is available under the MIT License. Feel free to modify and use it for educational purposes.
