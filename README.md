# 📧 Send Emails Using Python (Yahoo SMTP)

This project demonstrates how to send emails using Python’s built-in `smtplib` library and Yahoo’s SMTP server.

## 🚀 Features
- Send plain text emails via Yahoo Mail.
- Uses SMTP with TLS (`starttls()`).
- Simple Python script, no external dependencies.

---

## ⚙️ Requirements
- Python 3.8 or higher
- Yahoo Mail account
- An **App Password** from Yahoo (not your regular password!)

---

## 🔑 Setup Yahoo App Password
Yahoo (like Gmail) does not allow normal passwords for SMTP.  
You **must generate an App Password**:

1. Log in to [Yahoo Account Security](https://login.yahoo.com/account/security).
2. Enable **Two-step verification** (if not already enabled).
3. Click **"Generate app password"**.
4. Choose **Other App** → type `Python`.
5. Copy the generated **16-character password** (looks like `abcd efgh ijkl mnop`).
6. Use this password in the script instead of your real Yahoo password.

---

## ▶️ Usage

1. Clone or copy the project folder.
2. Edit `Sendemails.py` with your details:

```python
sender = "your_email@yahoo.com"
password = "your_app_password"   # NOT your real password!
recipient = "receiver_email@example.com"

**Sujay Roy**
