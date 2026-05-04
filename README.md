# 🔍 IP Reputation Checker

A simple Python script that checks the reputation of any IP address using the [VirusTotal API](https://www.virustotal.com/).

## 📋 What It Does

- Takes an IP address as input
- Queries the VirusTotal v3 API
- Displays a quick analysis report showing:
  - ✅ Harmless count
  - ❌ Malicious count
  - ⚪ Undetected count

## 🚀 How To Use

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ip-reputation-checker.git
   cd ip-reputation-checker
   ```

2. **Install dependencies**
   ```bash
   pip install requests
   ```

3. **Add your VirusTotal API key** in `automate.py`
   ```python
   API_KEY = "your_api_key_here"
   ```

4. **Run the script**
   ```bash
   python automate.py
   ```

5. **Enter any IP address when prompted**
   ```
   Paste the IP address to check: 8.8.8.8
   ```

## 📊 Sample Output

```
--- Analysis Report for 8.8.8.8 ---
Malicious Count: 0
Undetected Count: 18
Harmless Count: 61
```

## 🔑 Getting a VirusTotal API Key

1. Go to [virustotal.com](https://www.virustotal.com/)
2. Create a free account
3. Go to your profile → **API Key**
4. Copy and paste it into the script

## 🛠️ Requirements

- Python 3.x
- `requests` library
- VirusTotal API Key (free)

## ⚠️ Note

Never share or upload your real API key to GitHub. Keep it private.

---

Made by [YOUR NAME]
