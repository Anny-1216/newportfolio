import os, json, smtplib
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            visitor_name = data.get('name', 'Anonymous')
            visitor_score = data.get('score', 0)
            
            email_user = os.environ.get('GMAIL_USER')
            email_pass = os.environ.get('GMAIL_APP_PASS')
            
            if email_user and email_pass:
                msg = EmailMessage()
                msg.set_content(f"You have a new visitor on your portfolio!\n\nName: {visitor_name}\nTotal XP Farmed: {visitor_score} XP")
                msg['Subject'] = f"🎮 Portfolio Activity: {visitor_name} scored {visitor_score} XP!"
                msg['From'] = email_user
                msg['To'] = email_user 
                
                server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
                server.login(email_user, email_pass)
                server.send_message(msg)
                server.quit()

            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
        except Exception as e:
            self.send_response(500)
            self.end_headers()
