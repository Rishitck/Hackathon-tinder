# # gmail_sender.py
# from google.auth.transport.requests import Request
# from google.oauth2.credentials import Credentials
# from google_auth_oauthlib.flow import InstalledAppFlow
# from googleapiclient.discovery import build
# from email.mime.text import MIMEText
# import base64
# import os

# # If modifying these scopes, delete token.json
# SCOPES = ['https://www.googleapis.com/auth/gmail.send']

# def get_gmail_service():
#     creds = None
#     # Load token if existsInstalledAppFlow
#     if os.path.exists('token.json'):
#         creds = Credentials.from_authorized_user_file('token.json', SCOPES)
#     # Refresh or login
#     if not creds or not creds.valid:
#         if creds and creds.expired and creds.refresh_token:
#             creds.refresh(Request())
#         else:
#             flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
#             creds = flow.run_local_server(port=0)
#         # Save token
#         with open('token.json', 'w') as token:
#             token.write(creds.to_json())
#     return build('gmail', 'v1', credentials=creds)

# def send_email(service, to, subject, body):
#     """Send email via Gmail API"""
#     message = MIMEText(body)
#     message['to'] = to
#     message['from'] = 'me'  # Authenticated user
#     message['subject'] = subject

#     # Encode
#     raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
#     body = {'raw': raw}

#     # Send
#     service.users().messages().send(userId='me', body=body).execute()
