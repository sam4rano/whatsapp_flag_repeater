import hashlib
import requests
from database import log_message

def get_sha256_hash(data):
    """Returns SHA-256 hash of bytes data."""
    sha256_hash = hashlib.sha256()
    sha256_hash.update(data)
    return sha256_hash.hexdigest()

def hash_text(text):
    """Hashes a text string."""
    if not text:
        return None
    return get_sha256_hash(text.encode('utf-8'))

def hash_media(media_url):
    """Downloads media from URL and returns its hash."""
    if not media_url:
        return None
    
    try:
        response = requests.get(media_url)
        response.raise_for_status()
        return get_sha256_hash(response.content)
    except requests.RequestException as e:
        print(f"Error downloading media: {e}")
        return None

def process_message(group_id, text_body, media_url):
    """
    Processes a message (text or media) and checks for repetition.
    Returns a message string if flagged, None otherwise.
    """
    content_hash = None
    
    if media_url:
        content_hash = hash_media(media_url)
    elif text_body:
        content_hash = hash_text(text_body)
        
    if not content_hash:
        return None
        
    count = log_message(group_id, content_hash)
    
    if count > 1:
        return f"Flagged: This message has been forwarded to this group {count} times."
    
    return None

