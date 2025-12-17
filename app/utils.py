# app/utils.py

from datetime import datetime, timedelta


def calculate_next_watering(last_watered, frequency_days):
    return last_watered + timedelta(days=frequency_days)


def is_overdue(next_watering_date):
    today = datetime.today().date()
    return next_watering_date < today


# ---------- Caesar Cipher ----------

def caesar_cipher(text, shift, mode='encrypt'):
    """
    Simple Caesar Cipher.
    text: string to encrypt/decrypt
    shift: integer (e.g. 3)
    mode: 'encrypt' or 'decrypt'
    """
    if mode == 'decrypt':
        shift = -shift

    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result
