# 🛡️ Phishing Awareness Analyzer

A Streamlit-based cybersecurity application that analyzes emails for phishing indicators using rule-based detection techniques. The application identifies suspicious content, calculates a phishing risk score, generates visual reports, and stores scan history for future analysis.

---

## 📌 Features

### 📧 Email Analysis
- Analyze pasted email content
- Upload and analyze `.txt` email files
- Instant phishing detection

### 🔍 Phishing Detection
- Suspicious keyword detection
- URL detection
- Shortened URL detection
- Suspicious domain detection
- IP address URL detection
- Dangerous attachment detection (`.exe`, `.zip`, `.js`, etc.)
- Urgency phrase detection
- Password/OTP request detection
- Excessive punctuation detection

### 📊 Risk Assessment
- Risk Score (0–100)
- Risk Level Classification
  - 🟢 Low
  - 🟡 Medium
  - 🔴 High
- Detailed analysis summary

### 📈 Dashboard
- Total Emails Scanned
- Threats Detected
- Safe Emails
- Safe Percentage
- Email Classification Chart
- Risk Score History

### 📜 Scan History
- Stores every scan using SQLite
- Search previous scans
- Clear scan history
- Timestamp for each analysis

### 📄 PDF Report
- Generate downloadable PDF reports
- Includes:
  - Risk Score
  - Risk Level
  - Keywords
  - Links
  - Red Flags
  - Analysis Summary

---

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Plotly
- Pandas
- ReportLab
- Regular Expressions (Regex)

---


## 📂 Project Structure

```
Phishing-Awareness-Analyzer/
│
├── reports/
│
├── analyzer.py
├── app.py
├── database.py
├── keywords.py
├── report.py
├── utils.py
├── phishing_history.db
├── style.css
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Phishing-Awareness-Analyzer.git
```

### Move to the Project Folder

```bash
cd Phishing-Awareness-Analyzer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📷 Application Preview

### Dashboard
- Displays scan statistics and overall email security status.

### Email Analysis
- Analyze email content and receive a phishing risk score.

### Scan History
- View previously scanned emails and risk levels.

### Reports
- Download a detailed PDF report for each scan.

---

## 📊 Risk Levels

| Score | Risk Level |
|--------|------------|
| 0 – 30 | 🟢 Low |
| 31 – 70 | 🟡 Medium |
| 71 – 100 | 🔴 High |

---

## 🎯 Detection Techniques

The analyzer checks for:

- Suspicious keywords
- Embedded URLs
- Shortened URLs
- Suspicious domains
- IP-based URLs
- Dangerous attachments
- Urgency phrases
- Password/OTP requests
- Excessive exclamation marks

---

## 📄 Sample Test Emails

Examples included:

- Safe Office Email
- Meeting Reminder
- Fake Bank Email
- Microsoft Verification Scam
- Lottery Scam
- Dangerous Attachment Email
- Shortened URL Attack
- IP Address Login Email

---

## 🔮 Future Enhancements

- AI/ML-based phishing detection
- Email (.eml) support
- PDF email analysis
- VirusTotal integration
- Google Safe Browsing API
- User authentication
- Export to Excel
- Dark mode

---

## 👨‍💻 Author

**Nitya Yadav**

Cybersecurity Internship Project

DecodeLabs

---

