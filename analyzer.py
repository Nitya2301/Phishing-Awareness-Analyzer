import re
from keywords import PHISHING_KEYWORDS


def detect_keywords(message):
    """Find phishing keywords in the message."""
    found = []

    text = message.lower()

    for keyword in PHISHING_KEYWORDS:
        if keyword in text:
            found.append(keyword)

    return found


def detect_links(message):
    """Extract URLs."""
    pattern = r'https?://[^\s]+'
    return re.findall(pattern, message)


def detect_shortened_links(links):
    """Check for URL shorteners."""
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "goo.gl",
        "t.co",
        "is.gd",
        "ow.ly",
        "buff.ly",
        "cutt.ly"
    ]

    suspicious = []

    for link in links:
        for short in shorteners:
            if short in link:
                suspicious.append(link)

    return suspicious


def detect_urgency(message):
    words = [
        "urgent",
        "immediately",
        "act now",
        "limited time",
        "expire",
        "suspended"
    ]

    found = []

    text = message.lower()

    for word in words:
        if word in text:
            found.append(word)

    return found


def detect_password_request(message):
    words = [
        "password",
        "otp",
        "pin",
        "cvv",
        "credit card"
    ]

    found = []

    text = message.lower()

    for word in words:
        if word in text:
            found.append(word)

    return found


def calculate_score(
    keywords,
    links,
    short_links,
    urgency,
    passwords,
    suspicious_domains,
    ip_urls,
    dangerous_files,
    exclamation
):

    score = 0

    score += len(keywords) * 5
    score += len(links) * 10
    score += len(short_links) * 20
    score += len(urgency) * 10
    score += len(passwords) * 15
    score += len(suspicious_domains) * 20
    score += len(ip_urls) * 25
    score += len(dangerous_files) * 25

    if exclamation:
        score += 10

    return min(score, 100)


def risk_level(score):

    if score >= 80:
        return "🔴 HIGH"

    elif score >= 50:
        return "🟠 MEDIUM"

    elif score >= 20:
        return "🟡 LOW"

    else:
        return "🟢 SAFE"

def detect_suspicious_domains(links):

    suspicious = []

    bad_domains = [
        ".xyz",
        ".top",
        ".tk",
        ".ru",
        ".zip",
        ".click"
    ]

    for link in links:
        for domain in bad_domains:
            if domain in link:
                suspicious.append(link)

    return suspicious

import re

def detect_ip_urls(links):

    ip_links = []

    pattern = r"https?://(\d{1,3}\.){3}\d{1,3}"

    for link in links:
        if re.match(pattern, link):
            ip_links.append(link)

    return ip_links

def detect_dangerous_files(message):

    dangerous = []

    extensions = [
        ".exe",
        ".zip",
        ".rar",
        ".bat",
        ".js",
        ".scr"
    ]

    text = message.lower()

    for ext in extensions:
        if ext in text:
            dangerous.append(ext)

    return dangerous

def detect_excessive_exclamation(message):

    if message.count("!") >= 3:
        return True

    return False

import re

def detect_fake_sender(message):

    emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', message)

    suspicious = []

    suspicious_domains = [
        "gmail-security.com",
        "paypal-login.com",
        "verify-bank.xyz",
        "account-update.top"
    ]

    for email in emails:
        for domain in suspicious_domains:
            if domain in email:
                suspicious.append(email)

    return suspicious

def detect_all_caps(message):

    words = message.split()

    caps = []

    for word in words:
        if len(word) > 4 and word.isupper():
            caps.append(word)

    return caps

def detect_money_keywords(message):

    words = [
        "prize",
        "winner",
        "lottery",
        "cash",
        "reward",
        "claim",
        "gift card",
        "free money"
    ]

    found = []

    text = message.lower()

    for word in words:
        if word in text:
            found.append(word)

    return found

def detect_login_request(message):

    words = [
        "sign in",
        "login",
        "log in",
        "authenticate"
    ]

    found = []

    text = message.lower()

    for word in words:
        if word in text:
            found.append(word)

    return found