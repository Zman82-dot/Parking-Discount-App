from flask import Flask, render_template

app = Flask(__name__)
from flask import Flask, jsonify
import random
import string
import json
import time
# --- Flask App Initialization ---
app = Flask(__name__)
# --- Configuration (Centralized in Python) ---
DAILY_RATE = 44.00
DISCOUNT_AMOUNT = 26.00
GARAGE_NAME = "LAZ Parking"
VOUCHER_PREFIX = "LAZ-DISC-"
# Calculate the final rate once
FINAL_RATE = DAILY_RATE - DISCOUNT_AMOUNT
# --- Backend Logic (Adapted from discount_parking_app.py) ---
def generate_barcode_data(discounted_rate: float) -> str:
    """
    Generates a unique data string suitable for a Code 128 barcode.
    The format includes a prefix, the discounted rate (in cents), and a unique ID.
    """
    # Convert rate to cents (integer) to avoid float issues in the barcode data
    rate_in_cents = int(discounted_rate * 100)
    
    # Generate a unique 8-character alphanumeric ID
    unique_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    # Construct the final barcode data string
    # Format: PREFIX-RATECENT-UNIQUEID (e.g., LAZ-DISC-2600-A1B2C3D4)
    barcode_data = f"{VOUCHER_PREFIX}{rate_in_cents:04d}-{unique_id}"
    return barcode_data
# --- API Endpoint ---
@app.route('/api/generate_voucher', methods=['GET'])
def generate_voucher_api():
    """API endpoint to generate and return unique voucher data."""
    
    # 1. Generate the unique barcode data
    barcode_data = generate_barcode_data(FINAL_RATE)
    
    # 2. Return the data as JSON
    return jsonify({
        'final_rate': FINAL_RATE,
        'barcode_data': barcode_data,
        'timestamp': time.time()
    })
# --- Frontend Route ---



@app.route("/")
def hello_world():
    return render_template("index.html", title="Hello")
