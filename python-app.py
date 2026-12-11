from dotenv import load_dotenv
from flask import Flask, redirect, request
from requests.auth import HTTPBasicAuth
load_dotenv()

import requests
import os

PORT = os.getenv("PORT")
SECRET_TOKEN = os.getenv("SECRET_TOKEN")
DATABASE_WORKSPACE_ID = os.getenv("DATABASE_WORKSPACE_ID")
DATABASE_USERS_ID = os.getenv("DATABASE_USERS_ID")
DATABASE_BOTS_ID = os.getenv("DATABASE_BOTS_ID")
NOTION_VERSION = os.getenv("NOTION_VERSION")
CLIENT_ID = os.getenv("CLIENT_ID")
REDIRECT_URI = os.getenv("REDIRECT_URI")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

app = Flask(__name__)

@app.route("/login", methods=["GET"])
def display_login():
    return (
        '<a href="https://api.notion.com/v1/oauth/authorize?owner=user&client_id='
        + CLIENT_ID
        + "&redirect_uri="
        + REDIRECT_URI
        + '&response_type=code">Log in via Notion</a>'
    )

def fetch_token(code):
    url = "https://api.notion.com/v1/oauth/token"
    auth = HTTPBasicAuth(CLIENT_ID, SECRET_TOKEN)
    payload = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
    }
    response = requests.post(url, auth=auth, data=payload)
    print("Token request status:", response.status_code)
    return response

def register_user(token, workspace, username, email, bot_key, user_id):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": NOTION_VERSION,
    }

    workspace_data = {
        "parent": {"database_id": DATABASE_WORKSPACE_ID},
        "properties": {
            "Workspace": {"title": [{"text": {"content": workspace}}]}
        }
    }
    user_data = {
        "parent": {"database_id": DATABASE_USERS_ID},
        "properties": {
            "Name": {"title": [{"text": {"content": username}}]},
            "E-mail": {"rich_text": [{"text": {"content": email}}]},
            "User ID": {"rich_text": [{"text": {"content": user_id}}]}
        }
    }
    bot_data = {
        "parent": {"database_id": DATABASE_BOTS_ID},
        "properties": {
            "Token": {"title": [{"text": {"content": bot_key}}]}
        }
    }

    workspace_response = requests.post("https://api.notion.com/v1/pages", headers=headers, json=workspace_data)
    user_response = requests.post("https://api.notion.com/v1/pages", headers=headers, json=user_data)
    bot_response = requests.post("https://api.notion.com/v1/pages", headers=headers, json=bot_data)

    if workspace_response.status_code == 200:
        print("Workspace successfully added.")
    if user_response.status_code == 200:
        print("User successfully added.")
    if bot_response.status_code == 200:
        print("Bot successfully registered.")

def send_telegram_notification(name, email):
    message = f"Nieuwe gebruiker ingelogd: {name} ({email})"
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }
    requests.post(url, data=data)

@app.route("/oauth/redirect", methods=["GET"])
def handle_redirect():
    code = request.args.get("code")
    if not code:
        return "Authorization code is missing."

    token_response = fetch_token(code)
    if token_response.status_code != 200:
        return "Failed to retrieve token."

    access_token = token_response.json().get("access_token")
    if not access_token:
        return "Access token not found in response."

    user_data = token_response.json().get("owner", {}).get("user", {})
    if not user_data:
        return "User data not available."

    user_id = user_data.get("id", "Unknown ID")
    workspace_name = token_response.json().get("workspace_name", "Unknown workspace")
    bot_token = token_response.json().get("access_token", "No bot token")

    user_name = user_data.get("name", "Unnamed user")
    email = user_data.get("person", {}).get("email", "No email provided")

    register_user(access_token, workspace_name, user_name, email, bot_token, user_id)
    send_telegram_notification(user_name, email)

    return f"Welcome, {user_name}!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
