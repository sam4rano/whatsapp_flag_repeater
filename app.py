from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from utils import process_message
from database import init_db
import os

app = Flask(__name__)

# Initialize the database on startup
init_db()

@app.route('/webhook', methods=['POST'])
def webhook():
    # Get data from the request
    incoming_msg = request.values.get('Body', '').lower()
    sender = request.values.get('From')
    media_url = request.values.get('MediaUrl0')
    
    # In a real WhatsApp Group scenario with Twilio, the 'From' might be the sender's number.
    # However, usually bots interact 1-on-1 in Sandbox. 
    # We will treat the 'From' as the Group ID for this prototype, 
    # assuming the bot is receiving messages from a unique context.
    # If Twilio provided a specific 'GroupId' parameter, we would use that.
    group_id = sender 

    resp = MessagingResponse()
    msg = resp.message()

    # Process the message to check for repeats
    response_text = process_message(group_id, incoming_msg, media_url)

    if response_text:
        msg.body(response_text)
    else:
        # If not flagged, we don't necessarily need to reply, 
        # but for debugging/confirmation we can log or send a small ack if desired.
        # For this requirement, we only reply if flagged.
        pass

    return str(resp)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

