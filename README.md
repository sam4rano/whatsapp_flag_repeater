# WhatsApp Flag Repeater

A WhatsApp bot that flags repeated messages (text and media) in a group using Twilio API and Python.

## Features

- **Text Repetition Detection**: Hashes text content to find exact matches.
- **Media Repetition Detection**: Downloads and hashes media files (images, videos) to find exact duplicates.
- **Counter**: Alerts the group when a message has been forwarded/posted multiple times.

## Prerequisites

- Python 3.x
- A [Twilio](https://www.twilio.com/) account with WhatsApp Sandbox activated.
- [ngrok](https://ngrok.com/) (for local testing).

## Setup

1.  **Clone the repository**
    ```bash
    git clone <your-repo-url>
    cd whatsapp_flag_repeater
    ```

2.  **Create a Virtual Environment**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Environment Variables**
    Copy `.env.example` to `.env` (optional, mainly if expanding features requiring API keys):
    ```bash
    cp .env.example .env
    ```

## Running the Application

1.  **Start the Flask Server**
    ```bash
    python app.py
    ```
    The server will start on `http://127.0.0.1:5000`.

2.  **Expose Local Server (for Twilio)**
    Use ngrok to expose your local port 5000:
    ```bash
    ngrok http 5000
    ```
    Copy the `https` URL (e.g., `https://12345.ngrok.io`).

3.  **Configure Twilio Webhook**
    - Go to your Twilio Console > Messaging > Settings > WhatsApp Sandbox Settings.
    - Paste your ngrok URL appended with `/webhook` into the **When a message comes in** field.
      - Example: `https://12345.ngrok.io/webhook`
    - Save.

## Usage

1.  Join your Twilio Sandbox by sending the code (e.g., `join <word>`) to the Sandbox number.
2.  Send a message (text or image).
    - **First time**: No response (silently logged).
    - **Second time (same content)**: The bot will reply: "Flagged: This message has been forwarded to this group 2 times."

## Project Structure

- `app.py`: Main Flask application and webhook entry point.
- `database.py`: SQLite database setup and logging functions.
- `utils.py`: Hashing logic for text and media.
- `repeater.db`: Local SQLite database (created on first run).

