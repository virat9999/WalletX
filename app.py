"""
WalletX - AI-Powered Digital Finance Simulation Platform
A premium fintech application with advanced features
"""

import streamlit as st
import json
import os
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import io
import qrcode
import time

# ============================================
# CONFIGURATION & SETUP
# ============================================

st.set_page_config(
    page_title="WalletX - Next-Gen Digital Finance",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Data paths
DATA_DIR = "data"
USERS_FILE = os.path.join(DATA_DIR, "users.json")
WALLETS_FILE = os.path.join(DATA_DIR, "wallets.json")
TRANSACTIONS_FILE = os.path.join(DATA_DIR, "transactions.json")
REQUESTS_FILE = os.path.join(DATA_DIR, "requests.json")
NOTIFICATIONS_FILE = os.path.join(DATA_DIR, "notifications.json")
ACTIVITY_FILE = os.path.join(DATA_DIR, "activity.json")

# Currency symbols and conversion rates
CURRENCIES = {
    "INR": {"symbol": "₹", "name": "Indian Rupee", "rate": 1},
    "BTC": {"symbol": "₿", "name": "Bitcoin", "rate": 5200000},
    "ETH": {"symbol": "Ξ", "name": "Ethereum", "rate": 280000}
}

# ============================================
# CUSTOM CSS - PREMIUM DARK FINTECH THEME
# ============================================

def load_css():
    """Load custom premium dark fintech CSS"""
    st.markdown("""
    <style>
        /* Global Theme */
        .stApp {
            background: linear-gradient(135deg, #0a0e27 0%, #1a1f4d 50%, #0d1235 100%);
            color: #ffffff;
        }
        
        /* Main Container */
        .main .block-container {
            padding: 2rem 3rem;
            max-width: 1400px;
        }
        
        /* Typography */
        h1 {
            background: linear-gradient(90deg, #00d4ff, #7b2cbf);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700 !important;
            font-size: 2.5rem !important;
        }
        
        h2 {
            color: #ffffff !important;
            font-weight: 600 !important;
            font-size: 1.8rem !important;
        }
        
        h3 {
            color: #a0aec0 !important;
            font-weight: 500 !important;
        }
        
        /* Glassmorphism Cards */
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            transition: all 0.3s ease;
        }
        
        .glass-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 48px rgba(0, 212, 255, 0.15);
            border-color: rgba(0, 212, 255, 0.3);
        }
        
        /* Gradient Cards */
        .gradient-card-blue {
            background: linear-gradient(135deg, rgba(0, 212, 255, 0.2), rgba(0, 102, 255, 0.2));
            border: 1px solid rgba(0, 212, 255, 0.3);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
        }
        
        .gradient-card-purple {
            background: linear-gradient(135deg, rgba(123, 44, 191, 0.2), rgba(157, 78, 221, 0.2));
            border: 1px solid rgba(123, 44, 191, 0.3);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
        }
        
        .gradient-card-green {
            background: linear-gradient(135deg, rgba(0, 255, 136, 0.2), rgba(0, 200, 100, 0.2));
            border: 1px solid rgba(0, 255, 136, 0.3);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
        }
        
        /* Neon Buttons */
        .stButton > button {
            background: linear-gradient(90deg, #00d4ff, #7b2cbf) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.75rem 2rem !important;
            font-weight: 600 !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3) !important;
        }
        
        .stButton > button:hover {
            transform: scale(1.05);
            box-shadow: 0 6px 25px rgba(0, 212, 255, 0.5) !important;
        }
        
        /* Secondary Button */
        .stButton > button[kind="secondary"] {
            background: transparent !important;
            border: 2px solid #00d4ff !important;
            color: #00d4ff !important;
        }
        
        /* Input Fields */
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input,
        .stSelectbox > div > div > div {
            background: rgba(255, 255, 255, 0.08) !important;
            border: 1px solid rgba(255, 255, 255, 0.2) !important;
            border-radius: 12px !important;
            color: white !important;
            padding: 0.75rem 1rem !important;
        }
        
        .stTextInput > div > div > input:focus,
        .stNumberInput > div > div > input:focus {
            border-color: #00d4ff !important;
            box-shadow: 0 0 10px rgba(0, 212, 255, 0.3) !important;
        }
        
        /* Sidebar */
        .css-1d391kg, .css-163ttbj {
            background: rgba(10, 14, 39, 0.95) !important;
        }
        
        .stSidebar .stRadio > div {
            background: transparent !important;
        }
        
        .stSidebar .stRadio label {
            color: #a0aec0 !important;
            font-weight: 500 !important;
            padding: 0.5rem 1rem !important;
            border-radius: 8px !important;
            transition: all 0.2s ease;
        }
        
        .stSidebar .stRadio label:hover {
            background: rgba(0, 212, 255, 0.1) !important;
            color: #00d4ff !important;
        }
        
        /* Success/Error Messages */
        .stSuccess {
            background: rgba(0, 255, 136, 0.1) !important;
            border: 1px solid rgba(0, 255, 136, 0.3) !important;
            border-radius: 12px !important;
            color: #00ff88 !important;
        }
        
        .stError {
            background: rgba(255, 71, 87, 0.1) !important;
            border: 1px solid rgba(255, 71, 87, 0.3) !important;
            border-radius: 12px !important;
            color: #ff4757 !important;
        }
        
        .stWarning {
            background: rgba(255, 193, 7, 0.1) !important;
            border: 1px solid rgba(255, 193, 7, 0.3) !important;
            border-radius: 12px !important;
            color: #ffc107 !important;
        }
        
        .stInfo {
            background: rgba(0, 212, 255, 0.1) !important;
            border: 1px solid rgba(0, 212, 255, 0.3) !important;
            border-radius: 12px !important;
            color: #00d4ff !important;
        }
        
        /* DataFrames */
        .stDataFrame {
            background: rgba(255, 255, 255, 0.03) !important;
            border-radius: 12px !important;
            overflow: hidden !important;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            background: rgba(255, 255, 255, 0.05) !important;
            border-radius: 12px !important;
            padding: 0.5rem !important;
        }
        
        .stTabs [data-baseweb="tab"] {
            color: #a0aec0 !important;
            border-radius: 8px !important;
        }
        
        .stTabs [aria-selected="true"] {
            background: rgba(0, 212, 255, 0.2) !important;
            color: #00d4ff !important;
        }
        
        /* Animations */
        @keyframes pulse-glow {
            0%, 100% { box-shadow: 0 0 20px rgba(0, 212, 255, 0.3); }
            50% { box-shadow: 0 0 40px rgba(0, 212, 255, 0.6); }
        }
        
        @keyframes slide-up {
            from { transform: translateY(20px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }
        
        .animate-slide-up {
            animation: slide-up 0.5s ease-out;
        }
        
        /* Custom Scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(180deg, #00d4ff, #7b2cbf);
            border-radius: 4px;
        }
        
        /* Hide default elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Metric Cards */
        .metric-value {
            font-size: 2.5rem;
            font-weight: 700;
            background: linear-gradient(90deg, #00d4ff, #7b2cbf);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .metric-label {
            color: #a0aec0;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        /* Wallet Card */
        .wallet-card {
            background: linear-gradient(135deg, rgba(0, 212, 255, 0.1), rgba(123, 44, 191, 0.1));
            border: 1px solid rgba(0, 212, 255, 0.2);
            border-radius: 20px;
            padding: 2rem;
            position: relative;
            overflow: hidden;
        }
        
        .wallet-card::before {
            content: '';
            position: absolute;
            top: -50%;
            right: -50%;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle, rgba(0, 212, 255, 0.1) 0%, transparent 70%);
            animation: pulse-glow 4s ease-in-out infinite;
        }
        
        .wallet-id {
            font-family: 'Courier New', monospace;
            letter-spacing: 2px;
            color: #00d4ff;
            font-size: 1.1rem;
        }
        
        .wallet-balance {
            font-size: 2.5rem;
            font-weight: 700;
            color: #ffffff;
        }
        
        /* Status Badges */
        .badge {
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
        }
        
        .badge-success {
            background: rgba(0, 255, 136, 0.2);
            color: #00ff88;
            border: 1px solid rgba(0, 255, 136, 0.3);
        }
        
        .badge-warning {
            background: rgba(255, 193, 7, 0.2);
            color: #ffc107;
            border: 1px solid rgba(255, 193, 7, 0.3);
        }
        
        .badge-danger {
            background: rgba(255, 71, 87, 0.2);
            color: #ff4757;
            border: 1px solid rgba(255, 71, 87, 0.3);
        }
        
        .badge-info {
            background: rgba(0, 212, 255, 0.2);
            color: #00d4ff;
            border: 1px solid rgba(0, 212, 255, 0.3);
        }
        
        /* Loading Animation */
        .loading-spinner {
            width: 50px;
            height: 50px;
            border: 3px solid rgba(0, 212, 255, 0.3);
            border-top-color: #00d4ff;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        /* Notification Item */
        .notification-item {
            background: rgba(255, 255, 255, 0.05);
            border-left: 3px solid #00d4ff;
            border-radius: 0 12px 12px 0;
            padding: 1rem;
            margin: 0.5rem 0;
            transition: all 0.3s ease;
        }
        
        .notification-item:hover {
            background: rgba(255, 255, 255, 0.08);
            transform: translateX(5px);
        }
        
        .notification-unread {
            border-left-color: #00ff88;
            background: rgba(0, 255, 136, 0.05);
        }
        
        /* QR Container */
        .qr-container {
            background: white;
            padding: 1.5rem;
            border-radius: 16px;
            display: inline-block;
        }
    </style>
    """, unsafe_allow_html=True)

# ============================================
# DATA MANAGEMENT FUNCTIONS
# ============================================

def load_json(filepath: str) -> List[Dict]:
    """Load data from JSON file"""
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        st.error(f"Error loading {filepath}: {e}")
        return []

def save_json(filepath: str, data: List[Dict]) -> bool:
    """Save data to JSON file"""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        return True
    except Exception as e:
        st.error(f"Error saving {filepath}: {e}")
        return False

def generate_id(prefix: str) -> str:
    """Generate unique ID"""
    return f"{prefix}_{uuid.uuid4().hex[:8]}"

def get_timestamp() -> str:
    """Get current timestamp"""
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

# ============================================
# AUTHENTICATION SYSTEM
# ============================================

def init_session_state():
    """Initialize session state variables"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'current_user' not in st.session_state:
        st.session_state.current_user = None
    if 'page' not in st.session_state:
        st.session_state.page = "Dashboard"
    if 'loading' not in st.session_state:
        st.session_state.loading = False
    if 'notifications_count' not in st.session_state:
        st.session_state.notifications_count = 0
def authenticate_user(username: str, password: str) -> Optional[Dict]:
    """Authenticate user credentials"""
    users = load_json(USERS_FILE)
    for user in users:
        if user['username'] == username and user['password'] == password:
            return user
    return None

def register_user(username: str, email: str, password: str, full_name: str, phone: str) -> tuple:
    """Register new user"""
    users = load_json(USERS_FILE)
    
    # Check if username or email exists
    for user in users:
        if user['username'] == username:
            return False, "Username already exists"
        if user['email'] == email:
            return False, "Email already registered"
    
    # Create new user
    new_user = {
        "id": generate_id("usr"),
        "username": username,
        "email": email,
        "password": password,
        "full_name": full_name,
        "phone": phone,
        "is_admin": False,
        "created_at": get_timestamp(),
        "status": "active",
        "kyc_verified": False
    }
    
    users.append(new_user)
    save_json(USERS_FILE, users)
    
    # Create default INR wallet for new user
    create_default_wallet(new_user['id'])
    
    return True, "Registration successful"

def create_default_wallet(user_id: str):
    """Create default INR wallet for new user"""
    wallet = {
        "id": generate_id("wlt"),
        "user_id": user_id,
        "wallet_id": f"WX-{uuid.uuid4().hex[:4].upper()}-{uuid.uuid4().hex[:4].upper()}",
        "type": "INR",
        "balance": 10000.0,  # Signup bonus for new users
        "currency": "INR",
        "name": "Primary INR Wallet",
        "created_at": get_timestamp(),
        "status": "active"
    }
    
    wallets = load_json(WALLETS_FILE)
    wallets.append(wallet)
    save_json(WALLETS_FILE, wallets)
    
    # Log activity
    log_activity(user_id, "wallet_created", f"Created default INR wallet ({wallet['wallet_id']})")
    
    # Add notification
    add_notification(user_id, "success", "Welcome Bonus", 
                    "₹10,000 signup bonus credited to your new wallet!")

def logout():
    """Logout user"""
    st.session_state.authenticated = False
    st.session_state.current_user = None
    st.session_state.page = "Dashboard"
    st.rerun()

# ============================================
# WALLET SYSTEM
# ============================================

def get_user_wallets(user_id: str) -> List[Dict]:
    """Get all wallets for a user"""
    wallets = load_json(WALLETS_FILE)
    return [w for w in wallets if w['user_id'] == user_id]

def get_wallet_by_id(wallet_id: str) -> Optional[Dict]:
    """Get wallet by ID"""
    wallets = load_json(WALLETS_FILE)
    for w in wallets:
        if w['wallet_id'] == wallet_id or w['id'] == wallet_id:
            return w
    return None

def create_wallet(user_id: str, wallet_type: str, name: str) -> tuple:
    """Create new wallet with signup bonus"""
    wallet_type = wallet_type.upper()
    if wallet_type not in CURRENCIES:
        return False, "Invalid currency type"
    
    # Fixed signup bonus values
    bonus_map = {
        "INR": 10000.0,
        "BTC": 0.0015,
        "ETH": 0.048
    }
    opening_bonus = bonus_map.get(wallet_type, 0.0)
    
    wallet = {
        "id": generate_id("wlt"),
        "user_id": user_id,
        "wallet_id": f"WX-{uuid.uuid4().hex[:4].upper()}-{uuid.uuid4().hex[:4].upper()}",
        "type": wallet_type,
        "balance": opening_bonus,
        "currency": wallet_type,
        "name": name,
        "created_at": get_timestamp(),
        "status": "active"
    }
    
    wallets = load_json(WALLETS_FILE)
    wallets.append(wallet)
    save_json(WALLETS_FILE, wallets)
    
    # Log activity
    log_activity(user_id, "wallet_created", f"Created new {wallet_type} wallet ({wallet['wallet_id']})")
    
    # Add notification with bonus info
    bonus_text = format_currency(opening_bonus, wallet_type)
    add_notification(user_id, "success", "Wallet Created", 
                    f"Your new {CURRENCIES[wallet_type]['name']} wallet is ready! Signup bonus: {bonus_text}")
    
    return True, wallet

def update_wallet_balance(wallet_id: str, amount: float, operation: str = "add") -> bool:
    """Update wallet balance"""
    wallets = load_json(WALLETS_FILE)
    for w in wallets:
        if w['wallet_id'] == wallet_id or w['id'] == wallet_id:
            if operation == "add":
                w['balance'] += amount
            else:
                if w['balance'] < amount:
                    return False
                w['balance'] -= amount
            save_json(WALLETS_FILE, wallets)
            return True
    return False

def format_currency(amount: float, currency: str) -> str:
    """Format currency amount"""
    symbol = CURRENCIES.get(currency, {}).get('symbol', '₹')
    if currency == 'BTC':
        return f"{symbol}{amount:.4f}"
    elif currency == 'ETH':
        return f"{symbol}{amount:.2f}"
    else:
        return f"{symbol}{amount:,.2f}"

# ============================================
# TRANSACTION SYSTEM
# ============================================

def get_user_transactions(user_id: str, limit: int = 50) -> List[Dict]:
    """Get all transactions for a user"""
    transactions = load_json(TRANSACTIONS_FILE)
    user_txns = [t for t in transactions 
                 if t['sender_id'] == user_id or t['receiver_id'] == user_id]
    return sorted(user_txns, key=lambda x: x['timestamp'], reverse=True)[:limit]

def get_all_transactions(limit: int = 100) -> List[Dict]:
    """Get all transactions (admin)"""
    transactions = load_json(TRANSACTIONS_FILE)
    return sorted(transactions, key=lambda x: x['timestamp'], reverse=True)[:limit]

def calculate_fraud_score(sender_id: str, amount: float, currency: str, 
                          recent_transactions: List[Dict]) -> float:
    """Calculate fraud score using simulated AI detection"""
    score = 0.1  # Base score
    
    # High value transaction check
    if currency == 'INR':
        if amount > 50000:
            score += 0.3
        elif amount > 100000:
            score += 0.5
    elif currency in ['BTC', 'ETH']:
        # Convert to INR equivalent
        inr_value = amount * CURRENCIES[currency]['rate']
        if inr_value > 50000:
            score += 0.3
    
    # Rapid transaction check
    recent_count = len([t for t in recent_transactions 
                       if (datetime.now() - datetime.fromisoformat(t['timestamp'])).seconds < 3600])
    if recent_count > 5:
        score += 0.2
    
    # Flagged user check
    users = load_json(USERS_FILE)
    sender = next((u for u in users if u['id'] == sender_id), None)
    if sender and sender.get('status') == 'flagged':
        score += 0.4
    
    return min(score, 1.0)

def create_transaction(sender_id: str, sender_wallet_id: str, receiver_wallet_id: str, 
                      amount: float, description: str = "", category: str = "Transfer") -> tuple:
    """Create new transaction"""
    
    # Get wallets
    sender_wallet = get_wallet_by_id(sender_wallet_id)
    receiver_wallet = get_wallet_by_id(receiver_wallet_id)
    
    if not sender_wallet or not receiver_wallet:
        return False, "Invalid wallet ID"
    
    if sender_wallet['user_id'] != sender_id:
        return False, "Unauthorized sender"
    
    if sender_wallet['currency'] != receiver_wallet['currency']:
        return False, "Currency mismatch"
    
    currency = sender_wallet['currency']
    
    # Check balance
    if sender_wallet['balance'] < amount:
        return False, "Insufficient balance"
    
    # Get recent transactions for fraud detection
    recent_txns = get_user_transactions(sender_id, 20)
    fraud_score = calculate_fraud_score(sender_id, amount, currency, recent_txns)
    
    # Create transaction
    transaction = {
        "id": generate_id("txn"),
        "sender_id": sender_id,
        "sender_wallet": sender_wallet_id,
        "receiver_id": receiver_wallet['user_id'],
        "receiver_wallet": receiver_wallet_id,
        "amount": amount,
        "currency": currency,
        "type": "transfer",
        "status": "flagged" if fraud_score > 0.7 else "completed",
        "timestamp": get_timestamp(),
        "description": description,
        "fraud_score": fraud_score,
        "category": category
    }
    
    # Update balances if not high fraud
    if transaction['status'] == 'completed':
        update_wallet_balance(sender_wallet_id, amount, "subtract")
        update_wallet_balance(receiver_wallet_id, amount, "add")
        
        # Log activity for both users
        log_activity(sender_id, "transaction", f"Sent {format_currency(amount, currency)} to {receiver_wallet['user_id']}")
        log_activity(receiver_wallet['user_id'], "transaction", f"Received {format_currency(amount, currency)} from {sender_id}")
        
        # Add notifications
        add_notification(sender_id, "success", "Payment Sent", 
                        f"You sent {format_currency(amount, currency)}")
        add_notification(receiver_wallet['user_id'], "success", "Payment Received", 
                        f"You received {format_currency(amount, currency)}")
    else:
        # Alert for flagged transaction
        add_notification(sender_id, "warning", "Transaction Flagged", 
                        f"High-value transfer of {format_currency(amount, currency)} requires review")
    
    # Save transaction
    transactions = load_json(TRANSACTIONS_FILE)
    transactions.append(transaction)
    save_json(TRANSACTIONS_FILE, transactions)
    
    return True, transaction

# ============================================
# REQUEST SYSTEM
# ============================================

def get_user_requests(user_id: str) -> Dict[str, List[Dict]]:
    """Get requests for a user (sent and received)"""
    requests = load_json(REQUESTS_FILE)
    sent = [r for r in requests if r['requester_id'] == user_id]
    received = [r for r in requests if r['recipient_id'] == user_id]
    return {"sent": sent, "received": received}

def create_request(requester_id: str, requester_wallet_id: str, recipient_id: str, 
                  amount: float, description: str = "") -> tuple:
    """Create payment request"""
    
    wallet = get_wallet_by_id(requester_wallet_id)
    if not wallet or wallet['user_id'] != requester_id:
        return False, "Invalid wallet"
    
    request = {
        "id": generate_id("req"),
        "requester_id": requester_id,
        "requester_wallet": requester_wallet_id,
        "recipient_id": recipient_id,
        "amount": amount,
        "currency": wallet['currency'],
        "status": "pending",
        "timestamp": get_timestamp(),
        "description": description,
        "expiry": (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
    }
    
    requests = load_json(REQUESTS_FILE)
    requests.append(request)
    save_json(REQUESTS_FILE, requests)
    
    # Log activity
    log_activity(requester_id, "request_sent", f"Requested {format_currency(amount, wallet['currency'])} from {recipient_id}")
    log_activity(recipient_id, "request_received", f"Received request for {format_currency(amount, wallet['currency'])} from {requester_id}")
    
    # Add notification
    add_notification(recipient_id, "info", "Payment Request", 
                      f"{requester_id} is requesting {format_currency(amount, wallet['currency'])}")
    
    return True, request

def update_request_status(request_id: str, status: str, user_id: str) -> tuple:
    """Accept or reject request"""
    requests = load_json(REQUESTS_FILE)
    
    for r in requests:
        if r['id'] == request_id:
            if status == "accepted":
                # Create transaction
                success, result = create_transaction(
                    user_id,  # recipient becomes sender
                    get_user_wallets(user_id)[0]['wallet_id'],  # Use first wallet
                    r['requester_wallet'],
                    r['amount'],
                    f"Payment for: {r['description']}"
                )
                
                if not success:
                    return False, result
                
                r['status'] = 'accepted'
                r['completed_at'] = get_timestamp()
                
                add_notification(r['requester_id'], "success", "Request Accepted", 
                                f"Your request for {format_currency(r['amount'], r['currency'])} was accepted")
            else:
                r['status'] = 'rejected'
                add_notification(r['requester_id'], "info", "Request Rejected", 
                                f"Your request for {format_currency(r['amount'], r['currency'])} was rejected")
            
            save_json(REQUESTS_FILE, requests)
            return True, "Request updated"
    
    return False, "Request not found"

# ============================================
# NOTIFICATION SYSTEM
# ============================================

def get_user_notifications(user_id: str) -> List[Dict]:
    """Get notifications for user"""
    notifications = load_json(NOTIFICATIONS_FILE)
    return sorted([n for n in notifications if n['user_id'] == user_id], 
                  key=lambda x: x['timestamp'], reverse=True)

def add_notification(user_id: str, notif_type: str, title: str, message: str):
    """Add notification"""
    notification = {
        "id": generate_id("notif"),
        "user_id": user_id,
        "type": notif_type,
        "title": title,
        "message": message,
        "timestamp": get_timestamp(),
        "read": False,
        "action_url": "#"
    }
    
    notifications = load_json(NOTIFICATIONS_FILE)
    notifications.append(notification)
    save_json(NOTIFICATIONS_FILE, notifications)

def mark_notification_read(notification_id: str):
    """Mark notification as read"""
    notifications = load_json(NOTIFICATIONS_FILE)
    for n in notifications:
        if n['id'] == notification_id:
            n['read'] = True
            save_json(NOTIFICATIONS_FILE, notifications)
            return True
    return False

# ============================================
# ACTIVITY SYSTEM
# ============================================

def get_user_activity(user_id: str, limit: int = 20) -> List[Dict]:
    """Get activity feed for user"""
    activity = load_json(ACTIVITY_FILE)
    user_activity = [a for a in activity if a['user_id'] == user_id]
    return sorted(user_activity, key=lambda x: x['timestamp'], reverse=True)[:limit]

def log_activity(user_id: str, activity_type: str, description: str):
    """Log activity"""
    activity = {
        "id": generate_id("act"),
        "user_id": user_id,
        "type": activity_type,
        "description": description,
        "timestamp": get_timestamp()
    }
    
    activities = load_json(ACTIVITY_FILE)
    activities.append(activity)
    save_json(ACTIVITY_FILE, activities)

# ============================================
# QR CODE SYSTEM
# ============================================

def generate_qr_code(data: str) -> Image.Image:
    """Generate QR code image"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    return img

# ============================================
# UI COMPONENTS
# ============================================

def render_card(title: str, content: str, card_type: str = "default"):
    """Render a styled card"""
    card_class = "glass-card"
    if card_type == "blue":
        card_class = "gradient-card-blue"
    elif card_type == "purple":
        card_class = "gradient-card-purple"
    elif card_type == "green":
        card_class = "gradient-card-green"
    
    st.markdown(f"""
    <div class="{card_class} animate-slide-up">
        <h3 style="margin-top: 0; margin-bottom: 1rem; color: #00d4ff;">{title}</h3>
        {content}
    </div>
    """, unsafe_allow_html=True)

def render_metric_card(label: str, value: str, delta: str = None):
    """Render metric card"""
    delta_html = f'<div style="color: #00ff88; font-size: 0.9rem;">▲ {delta}</div>' if delta else ''
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)

def render_badge(text: str, badge_type: str = "info"):
    """Render status badge"""
    return f'<span class="badge badge-{badge_type}">{text}</span>'

def show_loading():
    """Show loading animation"""
    with st.spinner(""):
        st.markdown('<div class="loading-spinner"></div>', unsafe_allow_html=True)
        time.sleep(0.5)

# ============================================
# PAGE RENDERERS
# ============================================

def render_login_page():
    """Render login/register page"""
    
    # Center layout
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 3rem 0;">
            <h1 style="font-size: 3rem; margin-bottom: 0.5rem;">💎 WalletX</h1>
            <p style="color: #a0aec0; font-size: 1.2rem; letter-spacing: 2px;">Next-Gen Digital Finance</p>
        </div>
        """, unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])
        
        with tab1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            
            if st.button("Sign In", use_container_width=True):
                if username and password:
                    with st.spinner("Authenticating..."):
                        time.sleep(0.5)
                        user = authenticate_user(username, password)
                        if user:
                            st.session_state.authenticated = True
                            st.session_state.current_user = user
                            log_activity(user['id'], "login", "Logged in successfully")
                            st.success("Welcome back!")
                            time.sleep(0.3)
                            st.rerun()
                        else:
                            st.error("Invalid credentials")
                else:
                    st.warning("Please fill all fields")
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("""
            <div style="text-align: center; margin-top: 1rem; color: #a0aec0;">
                <p>Demo Accounts:</p>
                <p><code>rahul_sharma / rahul123</code> (User)</p>
                <p><code>admin / admin123</code> (Admin)</p>
            </div>
            """, unsafe_allow_html=True)
        
        with tab2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            new_username = st.text_input("Username", key="reg_username")
            new_email = st.text_input("Email", key="reg_email")
            new_full_name = st.text_input("Full Name", key="reg_name")
            new_phone = st.text_input("Phone", key="reg_phone")
            new_password = st.text_input("Password", type="password", key="reg_password")
            confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm")
            
            if st.button("Create Account", use_container_width=True):
                if all([new_username, new_email, new_full_name, new_phone, new_password]):
                    if new_password == confirm_password:
                        with st.spinner("Creating account..."):
                            time.sleep(0.5)
                            success, message = register_user(new_username, new_email, new_password, 
                                                            new_full_name, new_phone)
                            if success:
                                st.success(message)
                                time.sleep(0.3)
                                st.rerun()
                            else:
                                st.error(message)
                    else:
                        st.error("Passwords don't match")
                else:
                    st.warning("Please fill all fields")
            st.markdown('</div>', unsafe_allow_html=True)

def render_dashboard():
    """Render main dashboard"""
    user = st.session_state.current_user
    wallets = get_user_wallets(user['id'])
    transactions = get_user_transactions(user['id'], 5)
    
    # Calculate totals
    total_balance_inr = 0
    for w in wallets:
        if w['currency'] == 'INR':
            total_balance_inr += w['balance']
        else:
            total_balance_inr += w['balance'] * CURRENCIES[w['currency']]['rate']
    
    # Get transaction stats
    sent_total = sum(t['amount'] for t in transactions if t['sender_id'] == user['id'] and t['status'] == 'completed')
    received_total = sum(t['amount'] for t in transactions if t['receiver_id'] == user['id'] and t['status'] == 'completed')
    
    # Get pending requests
    requests_data = get_user_requests(user['id'])
    pending_requests = len([r for r in requests_data['received'] if r['status'] == 'pending'])
    
    # Header
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"""
        <h1>Welcome back, {user['full_name'].split()[0]}! 👋</h1>
        <p style="color: #a0aec0;">Here's what's happening with your finances today.</p>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style="text-align: right;">
            <p style="color: #a0aec0; margin: 0;">{datetime.now().strftime('%A, %B %d, %Y')}</p>
            <span class="badge badge-success">● Online</span>
        </div>
        """, unsafe_allow_html=True)
    
    # Metrics Row
    cols = st.columns(4)
    with cols[0]:
        render_metric_card("Total Balance", f"₹{total_balance_inr:,.0f}", "+2.5%")
    with cols[1]:
        render_metric_card("Total Sent", f"₹{sent_total:,.0f}")
    with cols[2]:
        render_metric_card("Total Received", f"₹{received_total:,.0f}")
    with cols[3]:
        render_metric_card("Pending Requests", str(pending_requests))
    
    # Main Content
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        # Wallets Overview
        st.markdown("### 💳 Your Wallets")
        wallet_cols = st.columns(len(wallets) if wallets else 1)
        
        for i, wallet in enumerate(wallets):
            with wallet_cols[i]:
                currency = wallet['currency']
                symbol = CURRENCIES[currency]['symbol']
                gradient = "gradient-card-blue" if currency == 'INR' else \
                          "gradient-card-purple" if currency == 'BTC' else "gradient-card-green"
                
                st.markdown(f"""
                <div class="{gradient}" style="text-align: center;">
                    <p style="margin: 0; color: #a0aec0; font-size: 0.9rem;">{wallet['name']}</p>
                    <h2 style="margin: 0.5rem 0; font-size: 1.8rem;">{format_currency(wallet['balance'], currency)}</h2>
                    <p class="wallet-id" style="font-size: 0.8rem;">{wallet['wallet_id']}</p>
                    {render_badge(wallet['status'], 'success' if wallet['status'] == 'active' else 'warning')}
                </div>
                """, unsafe_allow_html=True)
        
        # Quick Actions
        st.markdown("### ⚡ Quick Actions")
        action_cols = st.columns(4)
        
        with action_cols[0]:
            if st.button("💸 Send Money", use_container_width=True):
                st.session_state.page = "Send / Receive"
                st.rerun()
        with action_cols[1]:
            if st.button("📥 Request", use_container_width=True):
                st.session_state.page = "Requests"
                st.rerun()
        with action_cols[2]:
            if st.button("🔍 Scan QR", use_container_width=True):
                st.session_state.page = "Send / Receive"
                st.rerun()
        with action_cols[3]:
            if st.button("➕ Add Wallet", use_container_width=True):
                st.session_state.page = "Wallets"
                st.rerun()
        
        # Recent Transactions
        st.markdown("### 📊 Recent Transactions")
        if transactions:
            df_data = []
            for t in transactions:
                is_sender = t['sender_id'] == user['id']
                amount = format_currency(t['amount'], t['currency'])
                df_data.append({
                    'Type': 'Sent' if is_sender else 'Received',
                    'Amount': f"{'-' if is_sender else '+'}{amount}",
                    'To/From': t['receiver_id'] if is_sender else t['sender_id'],
                    'Date': datetime.fromisoformat(t['timestamp']).strftime('%b %d'),
                    'Status': t['status'].title()
                })
            
            df = pd.DataFrame(df_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No transactions yet")
    
    with col_right:
        # AI Insights
        st.markdown("### 🤖 AI Insights")
        st.markdown("""
        <div class="glass-card">
            <p style="color: #00d4ff; font-weight: 600;">💡 Smart Analysis</p>
            <p style="color: #a0aec0; font-size: 0.9rem;">
                You spent 15% less this week compared to last week. 
                Great job on savings!
            </p>
        </div>
        <div class="glass-card">
            <p style="color: #ffc107; font-weight: 600;">⚠️ Alert</p>
            <p style="color: #a0aec0; font-size: 0.9rem;">
                Your ETH wallet balance is below average. 
                Consider adding funds.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Recent Activity
        st.markdown("### 📢 Recent Activity")
        activity = get_user_activity(user['id'], 5)
        for act in activity:
            icon = "💰" if act['type'] == 'transaction' else \
                   "👛" if act['type'] == 'wallet_created' else \
                   "📨" if act['type'] == 'request_received' else "📝"
            
            time_str = datetime.fromisoformat(act['timestamp']).strftime('%I:%M %p')
            st.markdown(f"""
            <div class="notification-item">
                <div style="display: flex; justify-content: space-between; align-items: start;">
                    <div>
                        <span style="font-size: 1.2rem; margin-right: 0.5rem;">{icon}</span>
                        <span style="color: #ffffff; font-weight: 500;">{act['description']}</span>
                    </div>
                    <span style="color: #a0aec0; font-size: 0.75rem;">{time_str}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

def render_wallets():
    """Render wallets page"""
    user = st.session_state.current_user
    wallets = get_user_wallets(user['id'])
    
    # Back to Dashboard button
    if st.button("⬅ Back to Dashboard", key="back_wallets"):
        st.session_state.page = "Dashboard"
        st.rerun()
    
    st.markdown("<h1>👛 My Wallets</h1>", unsafe_allow_html=True)
    
    # Create new wallet button
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("➕ Create New Wallet", use_container_width=True):
            st.session_state.show_create_wallet = True
    
    # Create wallet form
    if st.session_state.get('show_create_wallet'):
        with st.expander("Create New Wallet", expanded=True):
            wallet_type = st.selectbox("Currency", list(CURRENCIES.keys()), 
                                      format_func=lambda x: f"{CURRENCIES[x]['symbol']} {CURRENCIES[x]['name']}")
            wallet_name = st.text_input("Wallet Name", f"My {CURRENCIES[wallet_type]['name']} Wallet")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Create", use_container_width=True):
                    if wallet_name:
                        success, result = create_wallet(user['id'], wallet_type, wallet_name)
                        if success:
                            st.success(f"Wallet created: {result['wallet_id']}")
                            st.session_state.show_create_wallet = False
                            time.sleep(0.5)
                            st.rerun()
                        else:
                            st.error(result)
            with col2:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.show_create_wallet = False
                    st.rerun()
    
    # Display wallets
    st.markdown("### Your Wallets")
    
    if not wallets:
        st.info("No wallets found")
        return
    
    for wallet in wallets:
        currency = wallet['currency']
        info = CURRENCIES[currency]
        
        with st.container():
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                st.markdown(f"""
                <div class="wallet-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <h3 style="margin: 0; color: #00d4ff;">{wallet['name']}</h3>
                            <p class="wallet-id">{wallet['wallet_id']}</p>
                            <p style="color: #a0aec0; margin: 0.5rem 0;">{info['name']}</p>
                        </div>
                        <div style="text-align: right;">
                            <div class="wallet-balance">{format_currency(wallet['balance'], currency)}</div>
                            <p style="color: #a0aec0; margin: 0; font-size: 0.9rem;">
                                ≈ ₹{wallet['balance'] * info['rate']:,.0f}
                            </p>
                        </div>
                    </div>
                    <div style="margin-top: 1rem;">
                        {render_badge(wallet['status'], 'success' if wallet['status'] == 'active' else 'warning')}
                        <span style="color: #a0aec0; margin-left: 1rem; font-size: 0.85rem;">
                            Created: {datetime.fromisoformat(wallet['created_at']).strftime('%b %d, %Y')}
                        </span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button(f"📤 Send from {wallet['wallet_id'][:8]}", key=f"send_{wallet['id']}"):
                    st.session_state.page = "Send / Receive"
                    st.session_state.selected_wallet = wallet['wallet_id']
                    st.rerun()
            
            with col3:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button(f"📋 Copy ID", key=f"copy_{wallet['id']}"):
                    st.code(wallet['wallet_id'])

def render_send_receive():
    """Render send/receive page"""
    user = st.session_state.current_user
    wallets = get_user_wallets(user['id'])
    
    # Back to Dashboard button
    if st.button("⬅ Back to Dashboard", key="back_send"):
        st.session_state.page = "Dashboard"
        st.rerun()
    
    st.markdown("<h1>💸 Send & Receive</h1>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["📤 Send Money", "📥 Receive", "📱 Scan QR"])
    
    with tab1:
        if not wallets:
            st.warning("Create a wallet first")
        else:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            
            sender_wallet = st.selectbox(
                "From Wallet",
                wallets,
                format_func=lambda w: f"{w['name']} ({format_currency(w['balance'], w['currency'])})",
                key="send_wallet"
            )
            
            recipient_wallet_id = st.text_input("Recipient Wallet ID", placeholder="WX-XXXX-XXXX")
            
            amount = st.number_input("Amount", min_value=0.0, value=0.0, step=100.0)
            
            description = st.text_input("Description (Optional)", "Payment")
            
            col1, col2 = st.columns([3, 1])
            with col2:
                if st.button("Send Payment", use_container_width=True):
                    if recipient_wallet_id and amount > 0:
                        if amount > sender_wallet['balance']:
                            st.error("Insufficient balance")
                        else:
                            with st.spinner("Processing..."):
                                time.sleep(1)
                                success, result = create_transaction(
                                    user['id'],
                                    sender_wallet['wallet_id'],
                                    recipient_wallet_id,
                                    amount,
                                    description
                                )
                                if success:
                                    if result['status'] == 'flagged':
                                        st.warning("⚠️ Transaction flagged for review due to high value")
                                    else:
                                        st.success(f"✅ Sent {format_currency(amount, sender_wallet['currency'])}")
                                    time.sleep(0.5)
                                    st.rerun()
                                else:
                                    st.error(result)
                    else:
                        st.warning("Please fill all fields")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        if not wallets:
            st.warning("Create a wallet first")
        else:
            st.markdown("### 📥 Receive Money")
            
            receive_wallet = st.selectbox(
                "Select Wallet to Receive",
                wallets,
                format_func=lambda w: f"{w['name']} - {w['wallet_id']}",
                key="receive_wallet"
            )
            
            st.markdown(f"""
            <div class="glass-card" style="text-align: center;">
                <h3 style="color: #00d4ff;">Your Wallet ID</h3>
                <p class="wallet-id" style="font-size: 1.5rem; padding: 1rem; 
                   background: rgba(0,212,255,0.1); border-radius: 12px;">
                    {receive_wallet['wallet_id']}
                </p>
                <p style="color: #a0aec0;">Share this ID with the sender</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Generate QR Code
            st.markdown("### 📱 QR Code")
            qr_img = generate_qr_code(receive_wallet['wallet_id'])
            buf = io.BytesIO()
            qr_img.save(buf, format='PNG')
            st.image(buf.getvalue(), use_column_width=False, width=200)
    
    with tab3:
        st.markdown("### 📷 Scan QR Code (Simulation)")
        
        scanned_id = st.text_input("Enter scanned Wallet ID", placeholder="WX-XXXX-XXXX")
        
        if scanned_id:
            wallet = get_wallet_by_id(scanned_id)
            if wallet:
                st.success(f"Found wallet: {wallet['name']} ({wallet['wallet_id']})")
                st.session_state.scanned_wallet = scanned_id
                if st.button("Proceed to Send"):
                    st.session_state.page = "Send / Receive"
                    st.rerun()
            else:
                st.error("Wallet not found")

def render_requests():
    """Render requests page"""
    user = st.session_state.current_user
    wallets = get_user_wallets(user['id'])
    requests_data = get_user_requests(user['id'])
    
    # Back to Dashboard button
    if st.button("⬅ Back to Dashboard", key="back_requests"):
        st.session_state.page = "Dashboard"
        st.rerun()
    
    st.markdown("<h1>📨 Payment Requests</h1>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["📥 Received", "📤 Sent", "➕ New Request"])
    
    with tab1:
        st.markdown("### Requests Received")
        received = [r for r in requests_data['received'] if r['status'] == 'pending']
        
        if not received:
            st.info("No pending requests")
        else:
            for req in received:
                requester = next((u for u in load_json(USERS_FILE) if u['id'] == req['requester_id']), None)
                requester_name = requester['full_name'] if requester else req['requester_id']
                
                with st.container():
                    col1, col2, col3 = st.columns([2, 1, 1])
                    
                    with col1:
                        st.markdown(f"""
                        <div class="glass-card">
                            <h4 style="margin: 0;">{requester_name}</h4>
                            <p style="color: #00d4ff; font-size: 1.5rem; margin: 0.5rem 0;">
                                {format_currency(req['amount'], req['currency'])}
                            </p>
                            <p style="color: #a0aec0; margin: 0;">{req['description']}</p>
                            <p style="color: #a0aec0; font-size: 0.8rem; margin: 0;">
                                Expires: {datetime.fromisoformat(req['expiry']).strftime('%b %d')}
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col2:
                        if st.button(f"✅ Accept", key=f"accept_{req['id']}", use_container_width=True):
                            with st.spinner("Processing..."):
                                time.sleep(0.5)
                                success, msg = update_request_status(req['id'], 'accepted', user['id'])
                                if success:
                                    st.success("Request accepted!")
                                    time.sleep(0.3)
                                    st.rerun()
                                else:
                                    st.error(msg)
                    
                    with col3:
                        if st.button(f"❌ Reject", key=f"reject_{req['id']}", use_container_width=True):
                            success, msg = update_request_status(req['id'], 'rejected', user['id'])
                            if success:
                                st.info("Request rejected")
                                time.sleep(0.3)
                                st.rerun()
    
    with tab2:
        st.markdown("### Requests Sent")
        sent = requests_data['sent']
        
        if not sent:
            st.info("No requests sent")
        else:
            for req in sent:
                recipient = next((u for u in load_json(USERS_FILE) if u['id'] == req['recipient_id']), None)
                recipient_name = recipient['full_name'] if recipient else req['recipient_id']
                
                status_color = 'success' if req['status'] == 'accepted' else \
                            'warning' if req['status'] == 'pending' else 'danger'
                
                st.markdown(f"""
                <div class="glass-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <h4 style="margin: 0;">To: {recipient_name}</h4>
                            <p style="color: #00d4ff; font-size: 1.3rem; margin: 0.5rem 0;">
                                {format_currency(req['amount'], req['currency'])}
                            </p>
                            <p style="color: #a0aec0; margin: 0;">{req['description']}</p>
                        </div>
                        <div style="text-align: right;">
                            {render_badge(req['status'].title(), status_color)}
                            <p style="color: #a0aec0; font-size: 0.8rem; margin-top: 0.5rem;">
                                {datetime.fromisoformat(req['timestamp']).strftime('%b %d')}
                            </p>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    with tab3:
        if not wallets:
            st.warning("Create a wallet first")
        else:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            
            request_wallet = st.selectbox(
                "Your Wallet",
                wallets,
                format_func=lambda w: f"{w['name']} ({w['wallet_id']})",
                key="req_wallet"
            )
            
            # Get all users except current
            all_users = [u for u in load_json(USERS_FILE) if u['id'] != user['id'] and not u.get('is_admin', False)]
            
            if all_users:
                recipient = st.selectbox(
                    "Request From",
                    all_users,
                    format_func=lambda u: f"{u['full_name']} ({u['username']})",
                    key="req_recipient"
                )
                
                req_amount = st.number_input("Amount", min_value=0.0, value=0.0, step=100.0)
                req_description = st.text_input("Description", "Payment request")
                
                if st.button("Send Request", use_container_width=True):
                    if req_amount > 0:
                        with st.spinner("Sending request..."):
                            time.sleep(0.5)
                            success, result = create_request(
                                user['id'],
                                request_wallet['wallet_id'],
                                recipient['id'],
                                req_amount,
                                req_description
                            )
                            if success:
                                st.success("Request sent!")
                                time.sleep(0.3)
                                st.rerun()
                            else:
                                st.error(result)
                    else:
                        st.warning("Enter an amount")
            else:
                st.info("No other users available")
            
            st.markdown('</div>', unsafe_allow_html=True)

def render_transactions():
    """Render transactions page"""
    user = st.session_state.current_user
    transactions = get_user_transactions(user['id'], 50)
    
    # Back to Dashboard button
    if st.button("⬅ Back to Dashboard", key="back_transactions"):
        st.session_state.page = "Dashboard"
        st.rerun()
    
    st.markdown("<h1>📊 Transaction History</h1>", unsafe_allow_html=True)
    
    if not transactions:
        st.info("No transactions yet")
        return
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    with col1:
        filter_type = st.selectbox("Filter", ["All", "Sent", "Received"])
    with col2:
        filter_status = st.selectbox("Status", ["All", "Completed", "Flagged"])
    with col3:
        filter_currency = st.selectbox("Currency", ["All"] + list(CURRENCIES.keys()))
    
    # Apply filters
    filtered = transactions
    if filter_type != "All":
        filtered = [t for t in filtered if (t['sender_id'] == user['id']) == (filter_type == "Sent")]
    if filter_status != "All":
        filtered = [t for t in filtered if t['status'].lower() == filter_status.lower()]
    if filter_currency != "All":
        filtered = [t for t in filtered if t['currency'] == filter_currency]
    
    # Display transactions
    st.markdown(f"**Showing {len(filtered)} transactions**")
    
    for t in filtered:
        is_sender = t['sender_id'] == user['id']
        other_user_id = t['receiver_id'] if is_sender else t['sender_id']
        other_user = next((u for u in load_json(USERS_FILE) if u['id'] == other_user_id), None)
        other_name = other_user['full_name'] if other_user else other_user_id[:8]
        
        status_color = 'success' if t['status'] == 'completed' else 'warning'
        
        icon = "📤" if is_sender else "📥"
        sign = "-" if is_sender else "+"
        
        with st.container():
            st.markdown(f"""
            <div class="glass-card" style="margin: 0.5rem 0;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <span style="font-size: 1.5rem; margin-right: 0.5rem;">{icon}</span>
                        <span style="font-weight: 600;">{t['description'] or 'Transfer'}</span>
                        <p style="color: #a0aec0; margin: 0.25rem 0; font-size: 0.9rem;">
                            {('To' if is_sender else 'From')}: {other_name} • 
                            {datetime.fromisoformat(t['timestamp']).strftime('%b %d, %Y %I:%M %p')}
                        </p>
                    </div>
                    <div style="text-align: right;">
                        <div style="font-size: 1.4rem; font-weight: 700; 
                                    color: {'#ff4757' if is_sender else '#00ff88'};">
                            {sign}{format_currency(t['amount'], t['currency'])}
                        </div>
                        <div style="margin-top: 0.25rem;">
                            {render_badge(t['status'].title(), status_color)}
                        </div>
                        {f'<div style="color: #ffc107; font-size: 0.8rem; margin-top: 0.25rem;">Fraud Score: {t["fraud_score"]:.0%}</div>' if t['fraud_score'] > 0.5 else ''}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

def render_analytics():
    """Render analytics page"""
    user = st.session_state.current_user
    transactions = get_user_transactions(user['id'], 100)
    
    st.markdown("<h1>📈 Analytics & Insights</h1>", unsafe_allow_html=True)
    
    if not transactions:
        st.info("Not enough data for analytics")
        return
    
    # Prepare data
    df = pd.DataFrame(transactions)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['month'] = df['timestamp'].dt.to_period('M')
    
    # Spending by category
    sent_txns = df[df['sender_id'] == user['id']]
    category_data = sent_txns.groupby('category')['amount'].sum().reset_index()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💰 Spending by Category")
        if not category_data.empty:
            fig = px.pie(category_data, values='amount', names='category',
                        color_discrete_sequence=px.colors.sequential.Blues_r)
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No spending data")
    
    with col2:
        st.markdown("### 📊 Monthly Trend")
        monthly_data = sent_txns.groupby('month')['amount'].sum().reset_index()
        monthly_data['month'] = monthly_data['month'].astype(str)
        
        if not monthly_data.empty:
            fig = px.bar(monthly_data, x='month', y='amount',
                        color_discrete_sequence=['#00d4ff'])
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                xaxis_title="Month",
                yaxis_title="Amount (₹)"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No monthly data")
    
    # AI Insights
    st.markdown("### 🤖 AI-Powered Insights")
    
    total_sent = sent_txns['amount'].sum() if not sent_txns.empty else 0
    total_received = df[df['receiver_id'] == user['id']]['amount'].sum() if not df[df['receiver_id'] == user['id']].empty else 0
    
    avg_transaction = sent_txns['amount'].mean() if not sent_txns.empty else 0
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="gradient-card-blue">
            <h4 style="margin: 0; color: #00d4ff;">📊 Transaction Volume</h4>
            <p style="font-size: 2rem; margin: 0.5rem 0; color: white;">{len(transactions)}</p>
            <p style="color: #a0aec0; margin: 0;">Total transactions</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="gradient-card-purple">
            <h4 style="margin: 0; color: #7b2cbf;">💸 Avg Transaction</h4>
            <p style="font-size: 2rem; margin: 0.5rem 0; color: white;">₹{avg_transaction:,.0f}</p>
            <p style="color: #a0aec0; margin: 0;">Per transaction</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        net_flow = total_received - total_sent
        color = "#00ff88" if net_flow > 0 else "#ff4757"
        st.markdown(f"""
        <div class="gradient-card-green">
            <h4 style="margin: 0; color: #00ff88;">🔄 Net Flow</h4>
            <p style="font-size: 2rem; margin: 0.5rem 0; color: {color};">₹{net_flow:,.0f}</p>
            <p style="color: #a0aec0; margin: 0;">Received - Sent</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Smart recommendations
    st.markdown("### 💡 Smart Recommendations")
    
    recommendations = []
    if total_sent > total_received * 1.5:
        recommendations.append("⚠️ Your spending is significantly higher than your income. Consider reviewing your budget.")
    if any(t['fraud_score'] > 0.5 for t in transactions):
        recommendations.append("🚨 Some transactions were flagged for review. Please verify your recent high-value transfers.")
    if not recommendations:
        recommendations.append("✅ Your financial activity looks healthy! Keep up the good work.")
    
    for rec in recommendations:
        st.info(rec)

def render_notifications():
    """Render notifications page"""
    user = st.session_state.current_user
    notifications = get_user_notifications(user['id'])
    
    # Back to Dashboard button
    if st.button("⬅ Back to Dashboard", key="back_notifications"):
        st.session_state.page = "Dashboard"
        st.rerun()
    
    st.markdown("<h1>🔔 Notifications</h1>", unsafe_allow_html=True)
    
    if not notifications:
        st.info("No notifications")
        return
    
    # Mark all as read button
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("✓ Mark All Read", use_container_width=True):
            for n in notifications:
                if not n['read']:
                    mark_notification_read(n['id'])
            st.success("All marked as read")
            time.sleep(0.3)
            st.rerun()
    
    # Display notifications
    for n in notifications:
        icon = {"success": "✅", "warning": "⚠️", "info": "ℹ️"}.get(n['type'], "🔔")
        unread_class = "notification-unread" if not n['read'] else ""
        time_str = datetime.fromisoformat(n['timestamp']).strftime('%b %d, %I:%M %p')
        
        st.markdown(f"""
        <div class="notification-item {unread_class}">
            <div style="display: flex; justify-content: space-between; align-items: start;">
                <div style="flex: 1;">
                    <div style="display: flex; align-items: center; gap: 0.5rem;">
                        <span style="font-size: 1.2rem;">{icon}</span>
                        <span style="font-weight: 600; color: white;">{n['title']}</span>
                        {f'<span class="badge badge-success">New</span>' if not n['read'] else ''}
                    </div>
                    <p style="color: #a0aec0; margin: 0.5rem 0;">{n['message']}</p>
                    <p style="color: #64748b; font-size: 0.8rem; margin: 0;">{time_str}</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if not n['read']:
            if st.button("Mark Read", key=f"read_{n['id']}"):
                mark_notification_read(n['id'])
                st.rerun()

def render_profile():
    """Render profile page"""
    user = st.session_state.current_user
    
    # Back to Dashboard button
    if st.button("⬅ Back to Dashboard", key="back_profile"):
        st.session_state.page = "Dashboard"
        st.rerun()
    
    st.markdown("<h1>👤 Profile</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 4rem;">👤</div>
            <h3 style="margin: 0.5rem 0;">{user['full_name']}</h3>
            <p style="color: #a0aec0;">@{user['username']}</p>
            {render_badge('Admin' if user.get('is_admin') else 'User', 'danger' if user.get('is_admin') else 'info')}
            <p style="color: #a0aec0; font-size: 0.85rem; margin-top: 1rem;">
                Member since {datetime.fromisoformat(user['created_at']).strftime('%B %Y')}
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### Account Information")
        
        st.text_input("Full Name", user['full_name'], disabled=True)
        st.text_input("Username", user['username'], disabled=True)
        st.text_input("Email", user['email'])
        st.text_input("Phone", user['phone'])
        
        st.markdown(f"""
        <p style="color: #a0aec0; margin-top: 1rem;">
            KYC Status: {render_badge('Verified' if user.get('kyc_verified') else 'Pending', 'success' if user.get('kyc_verified') else 'warning')}
        </p>
        <p style="color: #a0aec0;">
            Account Status: {render_badge(user.get('status', 'Active').title(), 'success' if user.get('status') == 'active' else 'danger')}
        </p>
        """, unsafe_allow_html=True)
        
        if st.button("Update Profile", use_container_width=True):
            st.success("Profile updated!")
        
        st.markdown('</div>', unsafe_allow_html=True)

def render_admin_panel():
    """Render admin panel"""
    user = st.session_state.current_user
    
    if not user.get('is_admin'):
        st.error("Unauthorized access")
        return
    
    st.markdown("<h1>⚙️ Admin Panel</h1>", unsafe_allow_html=True)
    
    # Stats
    users = load_json(USERS_FILE)
    wallets = load_json(WALLETS_FILE)
    transactions = load_json(TRANSACTIONS_FILE)
    
    cols = st.columns(4)
    with cols[0]:
        render_metric_card("Total Users", str(len(users)))
    with cols[1]:
        render_metric_card("Total Wallets", str(len(wallets)))
    with cols[2]:
        render_metric_card("Transactions", str(len(transactions)))
    with cols[3]:
        flagged = len([u for u in users if u.get('status') == 'flagged'])
        render_metric_card("Flagged Users", str(flagged))
    
    tab1, tab2, tab3 = st.tabs(["👥 Users", "💰 All Transactions", "🚨 Flagged Activity"])
    
    with tab1:
        st.markdown("### All Users")
        
        user_data = []
        for u in users:
            user_wallets = [w for w in wallets if w['user_id'] == u['id']]
            total_balance = sum(w['balance'] * CURRENCIES[w['currency']]['rate'] for w in user_wallets)
            
            user_data.append({
                'Name': u['full_name'],
                'Username': u['username'],
                'Email': u['email'],
                'Wallets': len(user_wallets),
                'Balance (₹)': f"₹{total_balance:,.0f}",
                'Status': u.get('status', 'Active'),
                'KYC': '✓' if u.get('kyc_verified') else '✗',
                'Admin': '✓' if u.get('is_admin') else '✗'
            })
        
        st.dataframe(pd.DataFrame(user_data), use_container_width=True, hide_index=True)
    
    with tab2:
        st.markdown("### All Transactions")
        
        all_txns = get_all_transactions(100)
        txn_data = []
        for t in all_txns:
            sender = next((u for u in users if u['id'] == t['sender_id']), None)
            receiver = next((u for u in users if u['id'] == t['receiver_id']), None)
            
            txn_data.append({
                'ID': t['id'][:12],
                'From': sender['full_name'] if sender else t['sender_id'][:8],
                'To': receiver['full_name'] if receiver else t['receiver_id'][:8],
                'Amount': format_currency(t['amount'], t['currency']),
                'Status': t['status'].title(),
                'Fraud Score': f"{t.get('fraud_score', 0):.0%}",
                'Date': datetime.fromisoformat(t['timestamp']).strftime('%b %d')
            })
        
        st.dataframe(pd.DataFrame(txn_data), use_container_width=True, hide_index=True)
    
    with tab3:
        st.markdown("### Flagged Transactions")
        
        flagged_txns = [t for t in transactions if t['status'] == 'flagged' or t.get('fraud_score', 0) > 0.5]
        
        if not flagged_txns:
            st.success("No flagged transactions")
        else:
            for t in flagged_txns:
                sender = next((u for u in users if u['id'] == t['sender_id']), None)
                
                st.markdown(f"""
                <div class="glass-card" style="border-left: 3px solid #ff4757;">
                    <h4 style="color: #ff4757; margin: 0;">⚠️ Suspicious Activity</h4>
                    <p style="margin: 0.5rem 0;">
                        User: <b>{sender['full_name'] if sender else t['sender_id']}</b> • 
                        Amount: <b>{format_currency(t['amount'], t['currency'])}</b>
                    </p>
                    <p style="color: #a0aec0; margin: 0;">
                        Fraud Score: <b>{t['fraud_score']:.0%}</b> • 
                        {t['description']}
                    </p>
                    <p style="color: #64748b; font-size: 0.8rem; margin-top: 0.5rem;">
                        {datetime.fromisoformat(t['timestamp']).strftime('%B %d, %Y at %I:%M %p')}
                    </p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("### Flagged Users")
        
        flagged_users = [u for u in users if u.get('status') == 'flagged']
        
        if not flagged_users:
            st.success("No flagged users")
        else:
            for u in flagged_users:
                st.markdown(f"""
                <div class="glass-card" style="border-left: 3px solid #ffc107;">
                    <h4 style="color: #ffc107; margin: 0;">⚠️ Flagged Account</h4>
                    <p style="margin: 0.5rem 0;">
                        <b>{u['full_name']}</b> (@{u['username']})
                    </p>
                    <p style="color: #a0aec0; margin: 0;">
                        Email: {u['email']} • Phone: {u['phone']}
                    </p>
                </div>
                """, unsafe_allow_html=True)

# ============================================
# MAIN APPLICATION
# ============================================

def main():
    """Main application entry point"""
    
    # Load custom CSS
    load_css()
    
    # Initialize session state
    init_session_state()
    
    # Check authentication
    if not st.session_state.authenticated:
        render_login_page()
        return
    
    # Sidebar Navigation
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <h2 style="margin: 0; background: linear-gradient(90deg, #00d4ff, #7b2cbf);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                💎 WalletX
            </h2>
            <p style="color: #a0aec0; font-size: 0.8rem; margin: 0;">Next-Gen Digital Finance</p>
        </div>
        <hr style="border-color: rgba(255,255,255,0.1);">
        """, unsafe_allow_html=True)
        
        user = st.session_state.current_user
        
        # User info
        st.markdown(f"""
        <div style="padding: 1rem; background: rgba(0,212,255,0.1); border-radius: 12px; margin-bottom: 1rem;">
            <p style="margin: 0; color: white; font-weight: 600;">{user['full_name']}</p>
            <p style="margin: 0; color: #a0aec0; font-size: 0.8rem;">@{user['username']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        pages = [
            ("Dashboard", "🏠"),
            ("Wallets", "👛"),
            ("Send / Receive", "💸"),
            ("Requests", "📨"),
            ("Transactions", "📊"),
            ("Analytics", "📈"),
            ("Notifications", "🔔"),
            ("Profile", "👤")
        ]
        
        if user.get('is_admin'):
            pages.append(("Admin Panel", "⚙️"))
        
        for page_nav, icon in pages:
            active = "background: rgba(0,212,255,0.2); color: #00d4ff; border-radius: 8px;" \
                    if st.session_state.page == page_nav else ""
            
            if st.button(f"{icon} {page_nav}", use_container_width=True, key=f"nav_{page_nav}"):
                st.session_state.page = page_nav
                st.rerun()
        
        st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 2rem 0;'>", unsafe_allow_html=True)
        
        if st.button("🚪 Logout", use_container_width=True):
            logout()
    
    # Render current page
    current_page = st.session_state.page
    
    if current_page == "Dashboard":
        render_dashboard()
    elif current_page == "Wallets":
        render_wallets()
    elif current_page == "Send / Receive":
        render_send_receive()
    elif current_page == "Requests":
        render_requests()
    elif current_page == "Transactions":
        render_transactions()
    elif current_page == "Analytics":
        render_analytics()
    elif current_page == "Notifications":
        render_notifications()
    elif current_page == "Profile":
        render_profile()
    elif current_page == "Admin Panel":
        render_admin_panel()

if __name__ == "__main__":
    main()
