from smtplib import SMTP

sender = "pythonc@myyahoo.com"
password = "your_app_password_here"
recipient = "roysujay723@gmail.com"

connect_server = SMTP("smtp.mail.yahoo.com", 587)
connect_server
connect_server.starttls()
connect_server.login(user = sender, password = password)
connect_server.sendmail(from_addr = sender, to_addrs = recipient, msg = "Hello from Python")

connect_server.close()


