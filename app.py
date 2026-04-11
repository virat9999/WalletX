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
        
        /* Professional Sidebar */
        .sidebar-nav {
            background: rgba(10, 14, 39, 0.98);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
            padding: 1rem 0;
        }
        
        .sidebar-item {
            display: flex;
            align-items: center;
            padding: 0.75rem 1.25rem;
            margin: 0.25rem 0.75rem;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.2s ease;
            color: #94a3b8;
            font-size: 0.9rem;
            font-weight: 500;
        }
        
        .sidebar-item:hover {
            background: rgba(0, 212, 255, 0.1);
            color: #00d4ff;
        }
        
        .sidebar-item.active {
            background: rgba(0, 212, 255, 0.15);
            color: #00d4ff;
            border-left: 3px solid #00d4ff;
        }
        
        .sidebar-icon {
            width: 24px;
            text-align: center;
            margin-right: 12px;
            font-size: 1.1rem;
        }
        
        .sidebar-collapsed .sidebar-item {
            justify-content: center;
            padding: 0.75rem;
        }
        
        .sidebar-collapsed .sidebar-icon {
            margin-right: 0;
        }
        
        /* Top Header Bar */
        .top-header {
            background: rgba(10, 14, 39, 0.95);
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: sticky;
            top: 0;
            z-index: 100;
            backdrop-filter: blur(10px);
        }
        
        .header-left {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .header-brand {
            font-size: 1.5rem;
            font-weight: 700;
            background: linear-gradient(90deg, #00d4ff, #7b2cbf);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .header-right {
            display: flex;
            align-items: center;
            gap: 1.5rem;
        }
        
        .header-user {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.5rem 1rem;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .header-avatar {
            width: 36px;
            height: 36px;
            border-radius: 50%;
            background: linear-gradient(135deg, #00d4ff, #7b2cbf);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1rem;
        }
        
        .header-info {
            display: flex;
            flex-direction: column;
        }
        
        .header-name {
            font-weight: 600;
            color: white;
            font-size: 0.9rem;
        }
        
        .header-status {
            display: flex;
            align-items: center;
            gap: 0.3rem;
            font-size: 0.75rem;
            color: #00ff88;
        }
        
        .status-dot {
            width: 6px;
            height: 6px;
            background: #00ff88;
            border-radius: 50%;
            animation: pulse 2s infinite;
        }
        
        .header-date {
            color: #94a3b8;
            font-size: 0.85rem;
        }
        
        .header-quick-actions {
            display: flex;
            gap: 0.5rem;
        }
        
        .quick-action-btn {
            padding: 0.5rem 1rem;
            background: rgba(0, 212, 255, 0.1);
            border: 1px solid rgba(0, 212, 255, 0.3);
            border-radius: 8px;
            color: #00d4ff;
            font-size: 0.85rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        
        .quick-action-btn:hover {
            background: rgba(0, 212, 255, 0.2);
            transform: translateY(-1px);
        }
        
        /* Overview Cards Row */
        .overview-section {
            margin-bottom: 2rem;
        }
        
        .overview-card {
            background: linear-gradient(135deg, rgba(0, 212, 255, 0.08), rgba(123, 44, 191, 0.08));
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 1.5rem;
            position: relative;
            overflow: hidden;
            transition: all 0.3s ease;
        }
        
        .overview-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #00d4ff, #7b2cbf);
        }
        
        .overview-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 40px rgba(0, 212, 255, 0.15);
            border-color: rgba(0, 212, 255, 0.3);
        }
        
        .overview-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            margin-bottom: 1rem;
        }
        
        .overview-icon.balance {
            background: rgba(0, 212, 255, 0.2);
        }
        
        .overview-icon.sent {
            background: rgba(255, 71, 87, 0.2);
        }
        
        .overview-icon.received {
            background: rgba(0, 255, 136, 0.2);
        }
        
        .overview-icon.pending {
            background: rgba(255, 193, 7, 0.2);
        }
        
        .overview-label {
            color: #94a3b8;
            font-size: 0.85rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.5rem;
        }
        
        .overview-value {
            font-size: 1.75rem;
            font-weight: 700;
            color: white;
        }
        
        .overview-change {
            font-size: 0.8rem;
            margin-top: 0.5rem;
        }
        
        .overview-change.positive {
            color: #00ff88;
        }
        
        .overview-change.negative {
            color: #ff4757;
        }
        
        /* Main Content Grid */
        .main-content {
            padding: 2rem;
            max-width: 1600px;
            margin: 0 auto;
        }
        
        /* Insights Panel */
        .insights-panel {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 1.5rem;
            height: fit-content;
        }
        
        .insights-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 1rem;
            padding-bottom: 1rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .insights-title {
            font-size: 1.1rem;
            font-weight: 600;
            color: white;
        }
        
        .insights-icon {
            font-size: 1.2rem;
        }
        
        .insight-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 1rem;
            margin-bottom: 0.75rem;
            border-left: 3px solid #00d4ff;
            transition: all 0.2s ease;
        }
        
        .insight-card:hover {
            background: rgba(255, 255, 255, 0.08);
            transform: translateX(3px);
        }
        
        .insight-card.warning {
            border-left-color: #ffc107;
        }
        
        .insight-card.success {
            border-left-color: #00ff88;
        }
        
        .insight-type {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.25rem;
        }
        
        .insight-type.ai {
            color: #00d4ff;
        }
        
        .insight-type.warning {
            color: #ffc107;
        }
        
        .insight-type.success {
            color: #00ff88;
        }
        
        .insight-text {
            color: #94a3b8;
            font-size: 0.9rem;
            line-height: 1.5;
        }
        
        /* Activity Feed */
        .activity-item {
            display: flex;
            align-items: start;
            gap: 0.75rem;
            padding: 0.75rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        .activity-item:last-child {
            border-bottom: none;
        }
        
        .activity-icon {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.9rem;
            flex-shrink: 0;
        }
        
        .activity-content {
            flex: 1;
        }
        
        .activity-title {
            color: white;
            font-size: 0.9rem;
            font-weight: 500;
        }
        
        .activity-time {
            color: #64748b;
            font-size: 0.75rem;
        }
        
        /* Responsive */
        @media (max-width: 1024px) {
            .sidebar-collapsed {
                display: none;
            }
            
            .main-content {
                padding: 1rem;
            }
            
            .top-header {
                padding: 1rem;
            }
            
            .header-quick-actions {
                display: none;
            }
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        /* PhonePe Style Additions */
        .phonepe-header {
            background: linear-gradient(135deg, #6739B7 0%, #5E2E91 100%);
            padding: 2rem;
            border-radius: 20px;
            margin-bottom: 2rem;
            box-shadow: 0 10px 40px rgba(103, 57, 183, 0.3);
        }
        
        .phonepe-balance {
            font-size: 3rem;
            font-weight: 700;
            color: white;
            text-align: center;
        }
        
        .phonepe-balance-label {
            color: rgba(255,255,255,0.8);
            font-size: 1rem;
            text-align: center;
            margin-bottom: 1rem;
        }
        
        .quick-actions-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1rem;
            margin: 2rem 0;
        }
        
        .quick-action-card {
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 16px;
            padding: 1.5rem 1rem;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .quick-action-card:hover {
            background: rgba(103, 57, 183, 0.2);
            transform: translateY(-3px);
            border-color: #6739B7;
        }
        
        .quick-action-icon {
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }
        
        .quick-action-label {
            font-size: 0.85rem;
            color: #a0aec0;
            font-weight: 500;
        }
        
        .service-card {
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 16px;
            padding: 1.5rem;
            text-align: center;
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .service-card:hover {
            background: rgba(255,255,255,0.08);
            transform: translateY(-3px);
            border-color: #6739B7;
        }
        
        .service-icon {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1rem;
            font-size: 1.8rem;
        }
        
        .scratch-card {
            background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            cursor: pointer;
            position: relative;
            overflow: hidden;
        }
        
        .scratch-card.scratched {
            background: linear-gradient(135deg, #00C853 0%, #64DD17 100%);
        }
        
        .scratch-overlay {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(135deg, #C0C0C0 0%, #808080 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 16px;
            font-weight: 700;
            color: white;
            font-size: 1.2rem;
        }
        
        .reward-badge {
            display: inline-block;
            padding: 0.5rem 1rem;
            background: linear-gradient(135deg, #6739B7, #9C27B0);
            border-radius: 20px;
            color: white;
            font-weight: 600;
            font-size: 0.85rem;
        }
        
        .transaction-item {
            display: flex;
            align-items: center;
            padding: 1rem;
            border-bottom: 1px solid rgba(255,255,255,0.05);
            transition: all 0.2s ease;
        }
        
        .transaction-item:hover {
            background: rgba(255,255,255,0.03);
        }
        
        .transaction-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            margin-right: 1rem;
        }
        
        .transaction-icon.sent {
            background: rgba(255, 71, 87, 0.2);
        }
        
        .transaction-icon.received {
            background: rgba(0, 255, 136, 0.2);
        }
        
        .transaction-icon.recharge {
            background: rgba(0, 212, 255, 0.2);
        }
        
        .transaction-icon.bill {
            background: rgba(255, 193, 7, 0.2);
        }
        
        .transaction-icon.scan {
            background: rgba(123, 44, 191, 0.2);
        }
        
        .amount-positive {
            color: #00ff88;
            font-weight: 600;
        }
        
        .amount-negative {
            color: #ff4757;
            font-weight: 600;
        }
        
        .insight-card-phonepe {
            background: rgba(103, 57, 183, 0.1);
            border-left: 4px solid #6739B7;
            border-radius: 0 12px 12px 0;
            padding: 1rem;
            margin-bottom: 1rem;
        }
        
        .notification-item-phonepe {
            display: flex;
            align-items: start;
            gap: 1rem;
            padding: 1rem;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }
        
        .notification-unread {
            background: rgba(103, 57, 183, 0.1);
            border-left: 3px solid #6739B7;
        }
        
        .contact-card {
            display: flex;
            align-items: center;
            padding: 1rem;
            background: rgba(255,255,255,0.03);
            border-radius: 12px;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        
        .contact-card:hover {
            background: rgba(255,255,255,0.08);
        }
        
        .contact-avatar {
            width: 48px;
            height: 48px;
            border-radius: 50%;
            background: linear-gradient(135deg, #6739B7, #9C27B0);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2rem;
            margin-right: 1rem;
        }
    </style>
    """, unsafe_allow_html=True)

# ============================================
# PHONEPE DATA SYSTEM
# ============================================

PHONEPE_DATA_FILE = os.path.join(DATA_DIR, "data.json")

def load_phonepe_data() -> Dict:
    """Load PhonePe simulation data"""
    try:
        if os.path.exists(PHONEPE_DATA_FILE):
            with open(PHONEPE_DATA_FILE, 'r') as f:
                return json.load(f)
    except Exception:
        pass
    
    # Default data structure
    return {
        "balance": 10000,
        "user": {"name": "User", "phone": "", "email": "", "upi_id": ""},
        "transactions": [],
        "recharges": [],
        "bills": [],
        "rewards": [],
        "scratch_cards": [],
        "contacts": [],
        "notifications": [],
        "merchants": []
    }

def save_phonepe_data(data: Dict):
    """Save PhonePe simulation data"""
    try:
        with open(PHONEPE_DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        st.error(f"Error saving data: {e}")

def add_transaction(data: Dict, txn_type: str, amount: float, **kwargs) -> Dict:
    """Add a transaction and update balance"""
    txn = {
        "id": f"txn_{uuid.uuid4().hex[:8]}",
        "type": txn_type,
        "amount": amount,
        "timestamp": get_timestamp(),
        "status": "completed",
        **kwargs
    }
    
    # Update balance
    if txn_type in ["sent", "recharge", "bill", "scan"]:
        data["balance"] -= amount
    elif txn_type in ["received", "add_money"]:
        data["balance"] += amount
    
    data["transactions"].insert(0, txn)
    
    # Add notification
    notification_messages = {
        "sent": f"You sent ₹{amount} to {kwargs.get('to', 'someone')}",
        "received": f"You received ₹{amount} from {kwargs.get('from_user', kwargs.get('from', 'someone'))}",
        "recharge": f"Recharge of ₹{amount} successful",
        "bill": f"Bill payment of ₹{amount} successful",
        "scan": f"Paid ₹{amount} to {kwargs.get('merchant', 'merchant')}",
        "add_money": f"Added ₹{amount} to wallet"
    }
    
    add_notification(data, txn_type, notification_messages.get(txn_type, f"Transaction of ₹{amount}"))
    
    # Trigger reward system (40% chance)
    if txn_type in ["sent", "recharge", "bill", "scan"] and random.random() < 0.4:
        generate_reward(data, amount)
    
    save_phonepe_data(data)
    return data

def add_notification(data: Dict, notif_type: str, message: str):
    """Add notification"""
    notification = {
        "id": f"notif_{uuid.uuid4().hex[:8]}",
        "type": notif_type,
        "title": notif_type.replace("_", " ").title(),
        "message": message,
        "timestamp": get_timestamp(),
        "read": False
    }
    data["notifications"].insert(0, notification)

def generate_reward(data: Dict, transaction_amount: float):
    """Generate reward for transaction"""
    reward_types = ["cashback", "scratch_card"]
    reward_type = random.choice(reward_types)
    
    if reward_type == "cashback":
        amount = random.randint(10, min(200, int(transaction_amount * 0.1)))
        reward = {
            "id": f"rwd_{uuid.uuid4().hex[:8]}",
            "type": "cashback",
            "amount": amount,
            "title": "Transaction Cashback",
            "description": f"₹{amount} cashback earned!",
            "timestamp": get_timestamp(),
            "claimed": False,
            "claimed_at": None
        }
        data["rewards"].append(reward)
        add_notification(data, "reward", f"You earned ₹{amount} cashback! Claim it now.")
    else:
        amount = random.randint(5, 50)
        scratch = {
            "id": f"sc_{uuid.uuid4().hex[:8]}",
            "amount": amount,
            "title": "Scratch & Win",
            "description": f"You won ₹{amount}!",
            "scratched": False,
            "created_at": get_timestamp()
        }
        data["scratch_cards"].append(scratch)
        add_notification(data, "reward", "You have a new scratch card waiting!")

def claim_reward(data: Dict, reward_id: str) -> bool:
    """Claim a reward"""
    for reward in data["rewards"]:
        if reward["id"] == reward_id and not reward["claimed"]:
            reward["claimed"] = True
            reward["claimed_at"] = get_timestamp()
            data["balance"] += reward["amount"]
            save_phonepe_data(data)
            return True
    return False

def scratch_card(data: Dict, card_id: str) -> Optional[int]:
    """Scratch a card and get reward"""
    for card in data["scratch_cards"]:
        if card["id"] == card_id and not card["scratched"]:
            card["scratched"] = True
            data["balance"] += card["amount"]
            save_phonepe_data(data)
            return card["amount"]
    return None

import random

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
    if 'sidebar_collapsed' not in st.session_state:
        st.session_state.sidebar_collapsed = False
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
# PHONEPE UI COMPONENTS
# ============================================

def render_phonepe_dashboard():
    """Render PhonePe-style dashboard"""
    data = load_phonepe_data()
    
    # Header with balance
    st.markdown(f"""
    <div class="phonepe-header">
        <div class="phonepe-balance-label">Available Balance</div>
        <div class="phonepe-balance">₹{data['balance']:,.0f}</div>
        <div style="text-align: center; margin-top: 1rem;">
            <span style="color: rgba(255,255,255,0.8); font-size: 0.9rem;">
                👤 {data['user']['name']} • 📱 {data['user']['phone']}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Actions Grid
    st.markdown("<h3 style='margin: 1.5rem 0 1rem 0;'>⚡ Quick Actions</h3>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("💸\n\nSend Money", use_container_width=True, key="dash_send"):
            st.session_state.page = "Send / Receive"
            st.session_state.phonepe_tab = "send"
            st.rerun()
    
    with col2:
        if st.button("📥\n\nReceive", use_container_width=True, key="dash_receive"):
            st.session_state.page = "Send / Receive"
            st.session_state.phonepe_tab = "receive"
            st.rerun()
    
    with col3:
        if st.button("📷\n\nScan & Pay", use_container_width=True, key="dash_scan"):
            st.session_state.page = "Send / Receive"
            st.session_state.phonepe_tab = "scan"
            st.rerun()
    
    with col4:
        if st.button("➕\n\nAdd Money", use_container_width=True, key="dash_add"):
            st.session_state.page = "Send / Receive"
            st.session_state.phonepe_tab = "add"
            st.rerun()
    
    # Recent Transactions
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("<h3 style='margin: 1.5rem 0 1rem 0;'>📊 Recent Transactions</h3>", unsafe_allow_html=True)
        
        if data['transactions']:
            for txn in data['transactions'][:5]:
                icon_map = {
                    "sent": ("📤", "sent", "-"),
                    "received": ("📥", "received", "+"),
                    "recharge": ("📱", "recharge", "-"),
                    "bill": ("📄", "bill", "-"),
                    "scan": ("📷", "scan", "-"),
                    "add_money": ("➕", "received", "+")
                }
                icon, icon_class, sign = icon_map.get(txn['type'], ("💰", "received", "+"))
                
                st.markdown(f"""
                <div class="transaction-item">
                    <div class="transaction-icon {icon_class}">{icon}</div>
                    <div style="flex: 1;">
                        <div style="color: white; font-weight: 500;">
                            {txn.get('description', txn['type'].title())}
                        </div>
                        <div style="color: #64748b; font-size: 0.8rem;">
                            {datetime.fromisoformat(txn['timestamp']).strftime('%b %d, %I:%M %p')}
                        </div>
                    </div>
                    <div class="{'amount-positive' if sign == '+' else 'amount-negative'}" 
                         style="font-size: 1.1rem; font-weight: 600;">
                        {sign}₹{txn['amount']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No transactions yet. Start using your wallet!")
        
        # View All Transactions button
        if st.button("📋 View All Transactions", use_container_width=True, key="view_all_txn"):
            st.session_state.page = "Transactions"
            st.rerun()
    
    with col_right:
        # Rewards Preview
        st.markdown("<h3 style='margin: 1.5rem 0 1rem 0;'>🎁 Rewards</h3>", unsafe_allow_html=True)
        
        unclaimed_rewards = [r for r in data['rewards'] if not r.get('claimed', False)]
        unscratched_cards = [c for c in data['scratch_cards'] if not c.get('scratched', False)]
        
        if unclaimed_rewards:
            for reward in unclaimed_rewards[:2]:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #6739B7, #9C27B0); 
                            padding: 1rem; border-radius: 12px; margin-bottom: 0.5rem;">
                    <div style="color: white; font-weight: 600;">{reward['title']}</div>
                    <div style="color: rgba(255,255,255,0.8); font-size: 0.9rem;">
                        {reward['description']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        if unscratched_cards:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #FFD700, #FFA500); 
                        padding: 1rem; border-radius: 12px; margin-bottom: 0.5rem;">
                <div style="color: #333; font-weight: 600;">🎫 {len(unscratched_cards)} Scratch Card(s)</div>
                <div style="color: #555; font-size: 0.9rem;">Tap to reveal your prize!</div>
            </div>
            """, unsafe_allow_html=True)
        
        if not unclaimed_rewards and not unscratched_cards:
            st.info("No active rewards. Make transactions to earn!")
        
        # View All Rewards button
        if st.button("🎁 View All Rewards", use_container_width=True, key="view_all_rewards"):
            st.session_state.page = "Rewards"
            st.rerun()
        
        # Notifications Preview
        st.markdown("<h3 style='margin: 1.5rem 0 1rem 0;'>🔔 Notifications</h3>", unsafe_allow_html=True)
        
        unread = [n for n in data['notifications'] if not n.get('read', False)]
        if unread:
            for notif in unread[:3]:
                st.markdown(f"""
                <div class="notification-item-phonepe {'notification-unread' if not notif.get('read') else ''}">
                    <div style="font-size: 1.5rem;">{'🔴' if not notif.get('read') else '⚪'}</div>
                    <div>
                        <div style="color: white; font-weight: 500;">{notif['title']}</div>
                        <div style="color: #64748b; font-size: 0.8rem;">{notif['message'][:50]}...</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No new notifications")
        
        # View All Notifications button
        if st.button("🔔 View All Notifications", use_container_width=True, key="view_all_notif"):
            st.session_state.page = "Notifications"
            st.rerun()

def render_phonepe_send_receive():
    """Render Send/Receive/Scan/Add Money page"""
    data = load_phonepe_data()
    
    tab = st.session_state.get('phonepe_tab', 'send')
    
    tabs = st.tabs(["💸 Send Money", "📥 Receive", "📷 Scan & Pay", "➕ Add Money"])
    
    # Send Money Tab
    with tabs[0]:
        st.markdown("<h2>Send Money</h2>", unsafe_allow_html=True)
        
        # Contact selection
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("<h4>Select Contact</h4>", unsafe_allow_html=True)
            
            # Favorite contacts
            favorites = [c for c in data['contacts'] if c.get('favorite', False)]
            
            if favorites:
                st.markdown("<p style='color: #a0aec0; font-size: 0.85rem;'>Favorites</p>", unsafe_allow_html=True)
                fav_cols = st.columns(min(len(favorites), 4))
                
                for i, contact in enumerate(favorites[:4]):
                    with fav_cols[i]:
                        if st.button(f"👤\n{contact['name']}", use_container_width=True, 
                                   key=f"fav_{contact['id']}"):
                            st.session_state.selected_contact = contact
        
            # All contacts
            st.markdown("<p style='color: #a0aec0; font-size: 0.85rem; margin-top: 1rem;'>All Contacts</p>", unsafe_allow_html=True)
            
            contact_names = [c['name'] for c in data['contacts']]
            selected_name = st.selectbox("Choose contact", contact_names, key="send_contact")
            selected_contact = next((c for c in data['contacts'] if c['name'] == selected_name), None)
        
        with col2:
            st.markdown("<h4>Or enter details</h4>", unsafe_allow_html=True)
            manual_phone = st.text_input("Phone/UPI ID", placeholder="+91-9876543210")
        
        # Amount input with session state
        st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 2rem 0;'>", unsafe_allow_html=True)
        
        # Initialize send_amount in session state
        if 'send_amount' not in st.session_state:
            st.session_state.send_amount = 100
        
        amount = st.number_input("Amount (₹)", min_value=1, max_value=int(data['balance']), 
                                 value=st.session_state.send_amount, step=50, key="send_amount_input")
        note = st.text_input("Add a note (optional)", placeholder="Lunch, Rent, etc.")
        
        # Quick amount buttons
        quick_cols = st.columns(4)
        quick_amounts = [100, 500, 1000, 2000]
        
        for i, (col, quick_amt) in enumerate(zip(quick_cols, quick_amounts)):
            with col:
                if st.button(f"₹{quick_amt}", use_container_width=True, key=f"quick_{quick_amt}"):
                    st.session_state.send_amount = quick_amt
                    st.rerun()
        
        # Send button with validation
        if st.button("💸 Send Money", use_container_width=True, type="primary"):
            recipient = selected_contact['name'] if selected_contact else (manual_phone or "Unknown")
            
            # Validation
            if not recipient or recipient == "Unknown":
                st.error("Please select a contact or enter a valid phone/UPI ID")
            elif amount <= 0:
                st.error("Please enter a valid amount")
            elif amount > data['balance']:
                st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
            else:
                # Processing simulation
                with st.spinner("Processing UPI payment..."):
                    time.sleep(1.5)
                
                add_transaction(data, "sent", amount, 
                              to=recipient,
                              description=note or f"Sent to {recipient}",
                              category="Transfer")
                
                st.success(f"✅ ₹{amount} sent to {recipient}!")
                st.info(f"UPI Ref: PAY{random.randint(1000000000, 9999999999)}")
                time.sleep(1)
                st.rerun()
    
    # Receive Tab
    with tabs[1]:
        st.markdown("<h2>Receive Money</h2>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="text-align: center; padding: 2rem; background: rgba(255,255,255,0.05); 
                        border-radius: 16px; border: 2px dashed rgba(103, 57, 183, 0.5);">
                <div style="font-size: 4rem; margin-bottom: 1rem;">📱</div>
                <h4>Your QR Code</h4>
                <p style="color: #a0aec0;">Others can scan to pay you</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.code(data['user'].get('upi_id', 'user@walletx'), language="text")
        
        with col2:
            st.markdown("<h4>Request Payment</h4>", unsafe_allow_html=True)
            
            req_contact = st.selectbox("From", [c['name'] for c in data['contacts']], key="req_contact")
            req_amount = st.number_input("Request Amount (₹)", min_value=1, value=500, step=50, key="req_amount")
            req_note = st.text_input("Message", placeholder="Please pay for...", key="req_note")
            
            if st.button("📨 Send Request", use_container_width=True, type="primary"):
                # Simulate receiving money (for demo)
                add_transaction(data, "received", req_amount,
                              from_user=req_contact,
                              description=req_note or f"Received from {req_contact}",
                              category="Transfer")
                
                st.success(f"Request sent to {req_contact}!")
                st.info(f"₹{req_amount} has been added to your balance (simulation)")
                time.sleep(1)
                st.rerun()
    
    # Scan & Pay Tab
    with tabs[2]:
        st.markdown("<h2>Scan & Pay</h2>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="text-align: center; padding: 3rem; background: rgba(0,0,0,0.3); 
                        border-radius: 16px; border: 2px dashed #6739B7;">
                <div style="font-size: 5rem; margin-bottom: 1rem;">📷</div>
                <h4>Scan QR Code</h4>
                <p style="color: #a0aec0;">Point camera at merchant QR</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🔍 Simulate Scan", use_container_width=True, type="primary"):
                st.session_state.scanned_merchant = True
        
        with col2:
            if st.session_state.get('scanned_merchant'):
                # Random merchant
                merchant = random.choice(data.get('merchants', [{'name': 'Local Store', 'category': 'Retail'}]))
                
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 3rem; margin-bottom: 0.5rem;">🏪</div>
                    <h4>{merchant['name']}</h4>
                    <p style="color: #a0aec0;">{merchant.get('category', 'Merchant')}</p>
                </div>
                """, unsafe_allow_html=True)
                
                scan_amount = st.number_input("Amount to Pay (₹)", min_value=1, max_value=int(data['balance']), 
                                            value=100, step=50, key="scan_amount")
                
                if st.button("💳 Pay Now", use_container_width=True, type="primary"):
                    if scan_amount > data['balance']:
                        st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
                    else:
                        # Processing simulation
                        with st.spinner(f"Processing payment to {merchant['name']}..."):
                            time.sleep(1.5)
                        
                        add_transaction(data, "scan", scan_amount,
                                      merchant=merchant['name'],
                                      description=f"Paid to {merchant['name']}",
                                      category="Scan & Pay")
                        
                        st.success(f"✅ ₹{scan_amount} paid to {merchant['name']}!")
                        st.info(f"Transaction ID: SCAN{random.randint(100000, 999999)}")
                        st.session_state.scanned_merchant = False
                        time.sleep(1)
                        st.rerun()
    
    # Add Money Tab
    with tabs[3]:
        st.markdown("<h2>Add Money to Wallet</h2>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="phonepe-header" style="margin-bottom: 2rem;">
            <div class="phonepe-balance-label">Current Balance</div>
            <div class="phonepe-balance">₹{data['balance']:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h4>Select Amount to Add</h4>", unsafe_allow_html=True)
        
        # Initialize add_amount in session state
        if 'add_amount' not in st.session_state:
            st.session_state.add_amount = 500
        
        add_cols = st.columns(4)
        add_amounts = [500, 1000, 2000, 5000]
        
        for i, (col, amt) in enumerate(zip(add_cols, add_amounts)):
            with col:
                if st.button(f"₹{amt}", use_container_width=True, key=f"add_quick_{amt}"):
                    st.session_state.add_amount = amt
                    st.rerun()
        
        custom_add = st.number_input("Or enter custom amount", min_value=10, max_value=50000, 
                                     value=st.session_state.add_amount, step=100, key="add_money_input")
        
        # Payment method
        st.markdown("<h4 style='margin-top: 1.5rem;'>Payment Method</h4>", unsafe_allow_html=True)
        payment_method = st.radio("", ["UPI", "Credit/Debit Card", "Net Banking"], horizontal=True)
        
        if st.button("➕ Add Money", use_container_width=True, type="primary"):
            final_amount = custom_add if custom_add > 0 else st.session_state.add_amount
            if final_amount > 0:
                # Show processing simulation
                with st.spinner("Processing payment..."):
                    time.sleep(1)
                
                add_transaction(data, "add_money", final_amount,
                              method=payment_method,
                              description=f"Added ₹{final_amount} via {payment_method}",
                              category="Wallet Top-up")
                
                st.success(f"₹{final_amount} added successfully via {payment_method}!")
                st.balloons()
                time.sleep(1)
                st.rerun()

def render_phonepe_services():
    """Render Recharge & Bill Payment services"""
    data = load_phonepe_data()
    
    st.markdown("<h2>📱 Recharge & Bill Payments</h2>", unsafe_allow_html=True)
    
    services_tabs = st.tabs(["📱 Mobile Recharge", "📺 DTH Recharge", "⚡ Electricity", "💧 Water", "🌐 Internet"])
    
    # Mobile Recharge
    with services_tabs[0]:
        st.markdown("<h3>Mobile Recharge</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            mobile_number = st.text_input("Mobile Number", placeholder="10-digit number", max_chars=10)
            operator = st.selectbox("Operator", ["Airtel", "Jio", "Vi", "BSNL"])
        
        with col2:
            circle = st.selectbox("Circle", ["Andhra Pradesh", "Telangana", "Tamil Nadu", "Karnataka", 
                                              "Maharashtra", "Delhi", "Mumbai", "Other"])
            
            # Show popular plans
            st.markdown("<h4>Popular Plans</h4>", unsafe_allow_html=True)
            plans = [
                {"price": 239, "validity": "28 Days", "data": "1.5GB/day"},
                {"price": 299, "validity": "28 Days", "data": "2GB/day + Unlimited Calls"},
                {"price": 719, "validity": "84 Days", "data": "1.5GB/day"},
                {"price": 2999, "validity": "365 Days", "data": "2GB/day"}
            ]
            
            selected_plan = st.selectbox("Select Plan", 
                                       [f"₹{p['price']} - {p['validity']} ({p['data']})" for p in plans])
            plan_price = int(selected_plan.split('₹')[1].split()[0]) if selected_plan else 0
        
        if st.button("📱 Recharge Now", use_container_width=True, type="primary"):
            # Validation
            if not mobile_number or len(mobile_number) != 10:
                st.error("Please enter a valid 10-digit mobile number")
            elif plan_price <= 0:
                st.error("Please select a valid plan")
            elif plan_price > data['balance']:
                st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
            else:
                # Processing simulation
                with st.spinner(f"Processing {operator} recharge..."):
                    time.sleep(1.5)
                
                add_transaction(data, "recharge", plan_price,
                              number=mobile_number,
                              operator=operator,
                              plan=selected_plan,
                              description=f"{operator} recharge for {mobile_number}",
                              category="Recharge")
                
                # Add to recharges list
                data['recharges'].insert(0, {
                    "id": f"rec_{uuid.uuid4().hex[:8]}",
                    "type": "mobile",
                    "number": mobile_number,
                    "operator": operator,
                    "amount": plan_price,
                    "plan": selected_plan,
                    "timestamp": get_timestamp(),
                    "status": "success"
                })
                save_phonepe_data(data)
                
                st.success(f"✅ ₹{plan_price} {operator} recharge successful for {mobile_number}!")
                st.info(f"Recharge ID: REC{random.randint(100000, 999999)}")
                time.sleep(1)
                st.rerun()
    
    # DTH Recharge
    with services_tabs[1]:
        st.markdown("<h3>DTH Recharge</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            dth_operator = st.selectbox("DTH Operator", ["Tata Play", "Dish TV", "Airtel Digital", "Sun Direct"])
            customer_id = st.text_input("Customer ID / Registered Mobile", placeholder="Enter ID")
        
        with col2:
            dth_amount = st.number_input("Recharge Amount", min_value=100, max_value=5000, value=300, step=50)
            
            st.markdown("<h4>Quick Select</h4>", unsafe_allow_html=True)
            dth_quick = st.radio("", ["₹200", "₹300", "₹500", "₹1000"], horizontal=True)
            if dth_quick:
                dth_amount = int(dth_quick.replace("₹", ""))
        
        if st.button("📺 Recharge DTH", use_container_width=True, type="primary"):
            # Validation
            if not customer_id:
                st.error("Please enter a Customer ID")
            elif dth_amount <= 0:
                st.error("Please enter a valid amount")
            elif dth_amount > data['balance']:
                st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
            else:
                # Processing simulation
                with st.spinner(f"Processing {dth_operator} DTH recharge..."):
                    time.sleep(1.5)
                
                add_transaction(data, "recharge", dth_amount,
                              operator=dth_operator,
                              customer_id=customer_id,
                              description=f"{dth_operator} DTH recharge",
                              category="DTH")
                
                st.success(f"✅ ₹{dth_amount} {dth_operator} DTH recharge successful!")
                st.info(f"Recharge ID: DTH{random.randint(100000, 999999)}")
                time.sleep(1)
                st.rerun()
    
    # Electricity Bill
    with services_tabs[2]:
        st.markdown("<h3>Electricity Bill Payment</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            elec_provider = st.selectbox("Electricity Board", 
                                       ["TSSPDCL", "TANGEDCO", "MSEDCL", "Adani Electricity", 
                                        "Tata Power", "BESCOM", "Other"])
            consumer_no = st.text_input("Consumer Number", placeholder="Enter consumer number")
        
        with col2:
            # Simulate bill fetch
            if st.button("🔍 Fetch Bill", use_container_width=True):
                st.session_state.elec_bill = {
                    "amount": random.randint(500, 3000),
                    "due_date": (datetime.now() + timedelta(days=random.randint(5, 15))).strftime("%Y-%m-%d"),
                    "bill_no": f"ELEC{random.randint(100000, 999999)}"
                }
        
        if st.session_state.get('elec_bill'):
            bill = st.session_state.elec_bill
            
            st.markdown(f"""
            <div class="glass-card" style="border-left: 4px solid #ffc107;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <h4 style="margin: 0; color: #ffc107;">Bill Details</h4>
                        <p style="margin: 0.5rem 0; color: #a0aec0;">Bill No: {bill['bill_no']}</p>
                        <p style="margin: 0; color: #a0aec0;">Due Date: {bill['due_date']}</p>
                    </div>
                    <div style="text-align: right;">
                        <div style="font-size: 2rem; font-weight: 700; color: white;">₹{bill['amount']}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("⚡ Pay Bill", use_container_width=True, type="primary"):
                if bill['amount'] > data['balance']:
                    st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
                else:
                    # Processing simulation
                    with st.spinner("Processing electricity bill payment..."):
                        time.sleep(1.5)
                    
                    add_transaction(data, "bill", bill['amount'],
                                  provider=elec_provider,
                                  consumer_no=consumer_no,
                                  bill_no=bill['bill_no'],
                                  description=f"{elec_provider} electricity bill",
                                  category="Electricity")
                    
                    data['bills'].insert(0, {
                        "id": f"bill_{uuid.uuid4().hex[:8]}",
                        "type": "electricity",
                        "provider": elec_provider,
                        "consumer_no": consumer_no,
                        "amount": bill['amount'],
                        "paid_date": get_timestamp(),
                        "status": "paid"
                    })
                    save_phonepe_data(data)
                    
                    st.success(f"✅ ₹{bill['amount']} electricity bill paid!")
                    st.info(f"Transaction ID: ELEC{random.randint(100000, 999999)}")
                    st.session_state.elec_bill = None
                    time.sleep(1)
                    st.rerun()
    
    # Water Bill
    with services_tabs[3]:
        st.markdown("<h3>Water Bill Payment</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            water_provider = st.selectbox("Water Board", 
                                         ["HMWS&SB", "Metro Water", "Delhi Jal Board", "BMC Water", "Other"])
            water_consumer = st.text_input("Consumer Number / Connection ID", placeholder="Enter ID")
        
        with col2:
            water_amount = st.number_input("Bill Amount", min_value=50, max_value=5000, value=250, step=10)
        
        if st.button("💧 Pay Water Bill", use_container_width=True, type="primary"):
            # Validation
            if not water_consumer:
                st.error("Please enter a Consumer Number")
            elif water_amount <= 0:
                st.error("Please enter a valid amount")
            elif water_amount > data['balance']:
                st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
            else:
                # Processing simulation
                with st.spinner(f"Processing {water_provider} water bill payment..."):
                    time.sleep(1.5)
                
                add_transaction(data, "bill", water_amount,
                              provider=water_provider,
                              consumer_no=water_consumer,
                              description=f"{water_provider} water bill",
                              category="Water")
                
                st.success(f"✅ ₹{water_amount} water bill paid!")
                st.info(f"Transaction ID: WTR{random.randint(100000, 999999)}")
                time.sleep(1)
                st.rerun()
    
    # Internet Bill
    with services_tabs[4]:
        st.markdown("<h3>Internet / Broadband Bill</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            isp = st.selectbox("Internet Provider", 
                              ["Airtel Broadband", "JioFiber", "ACT Fibernet", "Hathway", 
                               "You Broadband", "BSNL Broadband", "Other"])
            account_id = st.text_input("Account ID / Customer ID", placeholder="Enter ID")
        
        with col2:
            net_amount = st.number_input("Bill Amount", min_value=100, max_value=5000, value=999, step=50)
        
        if st.button("🌐 Pay Internet Bill", use_container_width=True, type="primary"):
            # Validation
            if not account_id:
                st.error("Please enter an Account ID")
            elif net_amount <= 0:
                st.error("Please enter a valid amount")
            elif net_amount > data['balance']:
                st.error(f"Insufficient balance! You have ₹{data['balance']:,.0f}")
            else:
                # Processing simulation
                with st.spinner(f"Processing {isp} broadband bill payment..."):
                    time.sleep(1.5)
                
                add_transaction(data, "bill", net_amount,
                              provider=isp,
                              account_id=account_id,
                              description=f"{isp} broadband bill",
                              category="Internet")
                
                st.success(f"✅ ₹{net_amount} internet bill paid!")
                st.info(f"Transaction ID: NET{random.randint(100000, 999999)}")
                time.sleep(1)
                st.rerun()

def render_phonepe_contacts():
    """Render contacts management"""
    data = load_phonepe_data()
    
    st.markdown("<h2>👥 My Contacts</h2>", unsafe_allow_html=True)
    
    # Add new contact
    with st.expander("➕ Add New Contact"):
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            new_name = st.text_input("Name", placeholder="Contact name")
        with col2:
            new_phone = st.text_input("Phone/UPI ID", placeholder="+91-9876543210")
        with col3:
            new_favorite = st.checkbox("Mark as Favorite", value=False)
        
        if st.button("Save Contact", use_container_width=True):
            if new_name and new_phone:
                data['contacts'].append({
                    "id": f"cnt_{uuid.uuid4().hex[:8]}",
                    "name": new_name,
                    "phone": new_phone,
                    "upi_id": f"{new_name.lower().replace(' ', '')}@walletx",
                    "favorite": new_favorite
                })
                save_phonepe_data(data)
                st.success(f"{new_name} added to contacts!")
                time.sleep(0.5)
                st.rerun()
    
    # Display contacts
    favorites = [c for c in data['contacts'] if c.get('favorite', False)]
    all_contacts = data['contacts']
    
    if favorites:
        st.markdown("<h3 style='color: #6739B7;'>⭐ Favorites</h3>", unsafe_allow_html=True)
        fav_cols = st.columns(min(len(favorites), 4))
        
        for i, contact in enumerate(favorites):
            with fav_cols[i % 4]:
                st.markdown(f"""
                <div class="contact-card">
                    <div class="contact-avatar">{contact['name'][0].upper()}</div>
                    <div>
                        <div style="color: white; font-weight: 600;">{contact['name']}</div>
                        <div style="color: #64748b; font-size: 0.8rem;">{contact['phone']}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("💸 Send", use_container_width=True, key=f"send_fav_{contact['id']}"):
                    st.session_state.selected_contact = contact
                    st.session_state.page = "Send / Receive"
                    st.rerun()
    
    st.markdown("<h3>All Contacts</h3>", unsafe_allow_html=True)
    
    for contact in all_contacts:
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            st.markdown(f"""
            <div style="display: flex; align-items: center; padding: 0.75rem;">
                <div class="contact-avatar" style="width: 40px; height: 40px; font-size: 1rem;">
                    {contact['name'][0].upper()}
                </div>
                <div>
                    <div style="color: white; font-weight: 500;">{contact['name']}
                        {' ⭐' if contact.get('favorite') else ''}</div>
                    <div style="color: #64748b; font-size: 0.8rem;">{contact['phone']}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            if st.button("💸 Send", use_container_width=True, key=f"send_{contact['id']}"):
                st.session_state.selected_contact = contact
                st.session_state.page = "Send / Receive"
                st.rerun()
        
        with col3:
            if st.button("🗑️", use_container_width=True, key=f"del_{contact['id']}"):
                data['contacts'] = [c for c in data['contacts'] if c['id'] != contact['id']]
                save_phonepe_data(data)
                st.rerun()

def render_phonepe_rewards():
    """Render rewards and scratch cards"""
    data = load_phonepe_data()
    
    st.markdown("<h2>🎁 Rewards Center</h2>", unsafe_allow_html=True)
    
    # Summary
    total_cashback = sum(r['amount'] for r in data['rewards'] if r.get('claimed', False))
    unclaimed_cashback = sum(r['amount'] for r in data['rewards'] if not r.get('claimed', False))
    unscratched = len([c for c in data['scratch_cards'] if not c.get('scratched', False)])
    
    cols = st.columns(3)
    with cols[0]:
        st.metric("Total Cashback Earned", f"₹{total_cashback}")
    with cols[1]:
        st.metric("Unclaimed Cashback", f"₹{unclaimed_cashback}")
    with cols[2]:
        st.metric("Scratch Cards", f"{unscratched} Available")
    
    st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 2rem 0;'>", unsafe_allow_html=True)
    
    # Scratch Cards Section
    st.markdown("<h3>🎫 Scratch Cards</h3>", unsafe_allow_html=True)
    
    unscratched_cards = [c for c in data['scratch_cards'] if not c.get('scratched', False)]
    scratched_cards = [c for c in data['scratch_cards'] if c.get('scratched', False)]
    
    if unscratched_cards:
        st.markdown("<p style='color: #a0aec0;'>Tap to reveal your prize!</p>", unsafe_allow_html=True)
        
        scratch_cols = st.columns(min(len(unscratched_cards), 3))
        
        for i, card in enumerate(unscratched_cards[:6]):
            with scratch_cols[i % 3]:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #FFD700, #FFA500); 
                            padding: 2rem; border-radius: 16px; text-align: center;
                            cursor: pointer; position: relative;">
                    <div style="font-size: 3rem;">🎁</div>
                    <div style="color: #333; font-weight: 700; margin-top: 0.5rem;">
                        SCRATCH CARD
                    </div>
                    <div style="color: #555; font-size: 0.8rem;">
                        Tap to reveal
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Scratch Now 🎉", use_container_width=True, key=f"scratch_{card['id']}"):
                    amount = scratch_card(data, card['id'])
                    if amount:
                        st.success(f"🎉 You won ₹{amount}!")
                        st.balloons()
                        time.sleep(1)
                        st.rerun()
    else:
        st.info("No scratch cards available. Make transactions to earn more!")
    
    # Show scratched cards history
    if scratched_cards:
        with st.expander("📜 Scratch History"):
            for card in scratched_cards[:5]:
                st.markdown(f"""
                <div style="display: flex; justify-content: space-between; padding: 0.5rem;
                            border-bottom: 1px solid rgba(255,255,255,0.05);">
                    <span style="color: #a0aec0;">
                        {datetime.fromisoformat(card['created_at']).strftime('%b %d, %Y')}
                    </span>
                    <span style="color: #00ff88; font-weight: 600;">+₹{card['amount']}</span>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 2rem 0;'>", unsafe_allow_html=True)
    
    # Cashback Rewards Section
    st.markdown("<h3>💰 Cashback Rewards</h3>", unsafe_allow_html=True)
    
    unclaimed_rewards = [r for r in data['rewards'] if not r.get('claimed', False)]
    claimed_rewards = [r for r in data['rewards'] if r.get('claimed', False)]
    
    if unclaimed_rewards:
        st.markdown("<p style='color: #00ff88;'>Claim your pending cashback!</p>", unsafe_allow_html=True)
        
        for reward in unclaimed_rewards:
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"""
                <div class="glass-card" style="border-left: 4px solid #6739B7;">
                    <h4 style="color: white; margin: 0;">{reward['title']}</h4>
                    <p style="color: #a0aec0; margin: 0.5rem 0;">{reward['description']}</p>
                    <p style="color: #64748b; font-size: 0.8rem; margin: 0;">
                        Earned: {datetime.fromisoformat(reward['timestamp']).strftime('%b %d, %Y')}
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div style="text-align: center; padding: 1rem;">
                    <div style="font-size: 2rem; font-weight: 700; color: #00ff88;">
                        ₹{reward['amount']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("Claim", use_container_width=True, type="primary", key=f"claim_{reward['id']}"):
                    if claim_reward(data, reward['id']):
                        st.success(f"₹{reward['amount']} claimed and added to wallet!")
                        time.sleep(1)
                        st.rerun()
    else:
        st.info("No unclaimed cashback rewards.")
    
    # Claimed history
    if claimed_rewards:
        with st.expander("📜 Claimed History"):
            for reward in claimed_rewards[:10]:
                claimed_at = reward.get('claimed_at', reward['timestamp'])
                st.markdown(f"""
                <div style="display: flex; justify-content: space-between; padding: 0.5rem;
                            border-bottom: 1px solid rgba(255,255,255,0.05);">
                    <span style="color: #a0aec0;">{reward['title']}</span>
                    <span style="color: #64748b;">
                        Claimed: {datetime.fromisoformat(claimed_at).strftime('%b %d, %Y')}
                    </span>
                </div>
                """, unsafe_allow_html=True)

def render_phonepe_notifications():
    """Render notifications center"""
    data = load_phonepe_data()
    
    st.markdown("<h2>🔔 Notifications</h2>", unsafe_allow_html=True)
    
    # Mark all as read button
    col1, col2 = st.columns([1, 1])
    with col1:
        unread_count = len([n for n in data['notifications'] if not n.get('read', False)])
        st.markdown(f"<p style='color: #a0aec0;'>You have {unread_count} unread notifications</p>", 
                   unsafe_allow_html=True)
    with col2:
        if st.button("Mark All as Read", use_container_width=True):
            for notif in data['notifications']:
                notif['read'] = True
            save_phonepe_data(data)
            st.rerun()
    
    st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 1rem 0;'>", unsafe_allow_html=True)
    
    # Display notifications
    if data['notifications']:
        for notif in data['notifications']:
            icon_map = {
                "transaction": "💰",
                "reward": "🎁",
                "bill": "📄",
                "recharge": "📱",
                "info": "ℹ️"
            }
            icon = icon_map.get(notif.get('type'), "📢")
            
            bg_style = "background: rgba(103, 57, 183, 0.1); border-left: 3px solid #6739B7;" if not notif.get('read') else ""
            
            st.markdown(f"""
            <div class="notification-item-phonepe" style="{bg_style}">
                <div style="font-size: 1.5rem;">{icon}</div>
                <div style="flex: 1;">
                    <div style="display: flex; justify-content: space-between; align-items: start;">
                        <div style="color: white; font-weight: 600;">{notif['title']}</div>
                        <div style="color: #64748b; font-size: 0.75rem;">
                            {datetime.fromisoformat(notif['timestamp']).strftime('%b %d, %I:%M %p')}
                        </div>
                    </div>
                    <div style="color: #a0aec0; font-size: 0.9rem; margin-top: 0.25rem;">
                        {notif['message']}
                    </div>
                </div>
                <div style="color: {'#00ff88' if not notif.get('read') else '#64748b'}; font-size: 0.7rem;">
                    {'● NEW' if not notif.get('read') else ''}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Mark individual as read
            if not notif.get('read'):
                if st.button("Mark Read", key=f"read_{notif['id']}"):
                    notif['read'] = True
                    save_phonepe_data(data)
                    st.rerun()
    else:
        st.info("No notifications yet")

def render_phonepe_insights():
    """Render AI insights and analytics"""
    data = load_phonepe_data()
    
    st.markdown("<h2>🤖 AI Insights</h2>", unsafe_allow_html=True)
    
    transactions = data.get('transactions', [])
    
    if not transactions:
        st.info("Not enough data for insights. Start making transactions!")
        return
    
    # Calculate metrics
    total_spent = sum(t['amount'] for t in transactions if t['type'] in ['sent', 'scan', 'recharge', 'bill'])
    total_received = sum(t['amount'] for t in transactions if t['type'] == 'received')
    
    # Category breakdown
    categories = {}
    for t in transactions:
        cat = t.get('category', 'Other')
        if t['type'] in ['sent', 'scan', 'recharge', 'bill']:
            categories[cat] = categories.get(cat, 0) + t['amount']
    
    # Top category
    top_category = max(categories.items(), key=lambda x: x[1]) if categories else ("None", 0)
    
    # Recent trend (compare last 7 days vs previous 7 days)
    now = datetime.now()
    last_7 = [t for t in transactions if (now - datetime.fromisoformat(t['timestamp'])).days <= 7]
    prev_7 = [t for t in transactions if 7 < (now - datetime.fromisoformat(t['timestamp'])).days <= 14]
    
    last_7_spent = sum(t['amount'] for t in last_7 if t['type'] in ['sent', 'scan', 'recharge', 'bill'])
    prev_7_spent = sum(t['amount'] for t in prev_7 if t['type'] in ['sent', 'scan', 'recharge', 'bill'])
    
    trend_change = ((last_7_spent - prev_7_spent) / prev_7_spent * 100) if prev_7_spent > 0 else 0
    
    # Display insights
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("<h3 style='color: #6739B7;'>💡 Smart Insights</h3>", unsafe_allow_html=True)
        
        # Spending Trend
        trend_color = "#ff4757" if trend_change > 30 else ("#00ff88" if trend_change < 0 else "#ffc107")
        trend_text = "📈 Spike Alert" if trend_change > 30 else ("📉 Great job saving!" if trend_change < 0 else "➡️ Stable spending")
        
        st.markdown(f"""
        <div class="insight-card-phonepe">
            <div style="color: {trend_color}; font-weight: 600; font-size: 0.9rem; margin-bottom: 0.5rem;">
                {trend_text}
            </div>
            <div style="color: #a0aec0; font-size: 0.9rem;">
                Your spending {'increased' if trend_change > 0 else 'decreased'} by {abs(trend_change):.1f}% 
                compared to last week.
                {' Consider reviewing your expenses.' if trend_change > 30 else ' Keep it up!'}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Top Category
        st.markdown(f"""
        <div class="insight-card-phonepe" style="border-left-color: #00d4ff;">
            <div style="color: #00d4ff; font-weight: 600; font-size: 0.9rem; margin-bottom: 0.5rem;">
                💳 Top Spending Category
            </div>
            <div style="color: #a0aec0; font-size: 0.9rem;">
                You spent the most on <b>{top_category[0]}</b> (₹{top_category[1]:,.0f}).
                This accounts for {(top_category[1]/total_spent*100):.1f}% of your total spending.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Savings suggestion
        monthly_income = total_received / max(len(transactions), 1) * 30
        suggested_savings = monthly_income * 0.2
        
        st.markdown(f"""
        <div class="insight-card-phonepe" style="border-left-color: #00ff88;">
            <div style="color: #00ff88; font-weight: 600; font-size: 0.9rem; margin-bottom: 0.5rem;">
                💰 Savings Suggestion
            </div>
            <div style="color: #a0aec0; font-size: 0.9rem;">
                Based on your pattern, you could save ₹{suggested_savings:,.0f} per month 
                by reducing non-essential expenses by just 10%.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Prediction
        avg_daily = total_spent / max(len(transactions), 1)
        projected_monthly = avg_daily * 30
        
        st.markdown(f"""
        <div class="insight-card-phonepe" style="border-left-color: #ffc107;">
            <div style="color: #ffc107; font-weight: 600; font-size: 0.9rem; margin-bottom: 0.5rem;">
                🔮 Spending Prediction
            </div>
            <div style="color: #a0aec0; font-size: 0.9rem;">
                At your current rate, you'll spend approximately ₹{projected_monthly:,.0f} this month.
                {' Consider setting a budget!' if projected_monthly > 15000 else ' You\'re within a healthy range.'}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<h3>📊 Quick Stats</h3>", unsafe_allow_html=True)
        
        st.metric("Total Spent", f"₹{total_spent:,.0f}")
        st.metric("Total Received", f"₹{total_received:,.0f}")
        st.metric("Transactions", len(transactions))
        st.metric("Cashback Earned", f"₹{sum(r['amount'] for r in data.get('rewards', []) if r.get('claimed'))}")
        
        # Activity pattern
        st.markdown("<h4 style='margin-top: 1.5rem;'>Most Active</h4>", unsafe_allow_html=True)
        
        if transactions:
            # Find most active day
            day_counts = {}
            for t in transactions:
                day = datetime.fromisoformat(t['timestamp']).strftime('%A')
                day_counts[day] = day_counts.get(day, 0) + 1
            
            most_active_day = max(day_counts.items(), key=lambda x: x[1])[0] if day_counts else "N/A"
            st.markdown(f"<p style='color: #a0aec0;'>📅 {most_active_day}</p>", unsafe_allow_html=True)

def render_phonepe_transaction_history():
    """Render detailed transaction history"""
    data = load_phonepe_data()
    
    st.markdown("<h2>📊 Transaction History</h2>", unsafe_allow_html=True)
    
    # Filter options
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        filter_type = st.selectbox("Filter by Type", 
                                   ["All", "Sent", "Received", "Recharge", "Bill Payment", "Scan & Pay", "Add Money"])
    with col2:
        sort_by = st.selectbox("Sort by", ["Latest First", "Oldest First", "Amount (High to Low)"])
    with col3:
        date_range = st.selectbox("Date Range", ["All Time", "Last 7 Days", "Last 30 Days", "This Month"])
    
    # Filter transactions
    filtered = data.get('transactions', [])
    
    if filter_type != "All":
        type_map = {
            "Sent": "sent",
            "Received": "received",
            "Recharge": "recharge",
            "Bill Payment": "bill",
            "Scan & Pay": "scan",
            "Add Money": "add_money"
        }
        filtered = [t for t in filtered if t['type'] == type_map.get(filter_type, filter_type.lower())]
    
    # Date filter
    now = datetime.now()
    if date_range == "Last 7 Days":
        filtered = [t for t in filtered if (now - datetime.fromisoformat(t['timestamp'])).days <= 7]
    elif date_range == "Last 30 Days":
        filtered = [t for t in filtered if (now - datetime.fromisoformat(t['timestamp'])).days <= 30]
    elif date_range == "This Month":
        filtered = [t for t in filtered if datetime.fromisoformat(t['timestamp']).month == now.month]
    
    # Sort
    if sort_by == "Latest First":
        filtered = sorted(filtered, key=lambda x: x['timestamp'], reverse=True)
    elif sort_by == "Oldest First":
        filtered = sorted(filtered, key=lambda x: x['timestamp'])
    elif sort_by == "Amount (High to Low)":
        filtered = sorted(filtered, key=lambda x: x['amount'], reverse=True)
    
    # Summary
    total_filtered = sum(t['amount'] for t in filtered)
    st.markdown(f"<p style='color: #a0aec0;'>Showing {len(filtered)} transactions • Total: ₹{total_filtered:,.0f}</p>",
                 unsafe_allow_html=True)
    
    st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 1rem 0;'>", unsafe_allow_html=True)
    
    # Display transactions
    if filtered:
        for txn in filtered:
            icon_map = {
                "sent": ("📤", "sent", "-", "#ff4757"),
                "received": ("📥", "received", "+", "#00ff88"),
                "recharge": ("📱", "recharge", "-", "#ffc107"),
                "bill": ("📄", "bill", "-", "#ffc107"),
                "scan": ("📷", "scan", "-", "#6739B7"),
                "add_money": ("➕", "received", "+", "#00ff88")
            }
            icon, icon_class, sign, color = icon_map.get(txn['type'], ("💰", "received", "+", "#00ff88"))
            
            st.markdown(f"""
            <div class="transaction-item">
                <div class="transaction-icon {icon_class}">{icon}</div>
                <div style="flex: 1;">
                    <div style="color: white; font-weight: 500;">
                        {txn.get('description', txn['type'].title())}
                    </div>
                    <div style="color: #64748b; font-size: 0.8rem;">
                        {datetime.fromisoformat(txn['timestamp']).strftime('%b %d, %Y at %I:%M %p')}
                        {' • ' + txn.get('category', '') if txn.get('category') else ''}
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="color: {color}; font-size: 1.2rem; font-weight: 600;">
                        {sign}₹{txn['amount']}
                    </div>
                    <div style="color: #64748b; font-size: 0.75rem;">
                        {txn.get('status', 'Completed').title()}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No transactions match your filters")

def render_phonepe_profile():
    """Render enhanced profile page"""
    data = load_phonepe_data()
    user = st.session_state.current_user
    
    st.markdown("<h2>👤 My Profile</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div class="glass-card" style="text-align: center;">
            <div style="width: 100px; height: 100px; border-radius: 50%; 
                        background: linear-gradient(135deg, #6739B7, #9C27B0);
                        display: flex; align-items: center; justify-content: center;
                        margin: 0 auto 1rem auto; font-size: 3rem;">
                {user['full_name'][0].upper()}
            </div>
            <h3 style="margin: 0;">{user['full_name']}</h3>
            <p style="color: #a0aec0; margin: 0.5rem 0;">@{user['username']}</p>
            <p style="color: #64748b; font-size: 0.85rem; margin: 0;">
                Member since {datetime.fromisoformat(user['created_at']).strftime('%B %Y')}
            </p>
            <div style="margin-top: 1rem;">
                {render_badge('Admin' if user.get('is_admin') else 'Verified User', 
                             'danger' if user.get('is_admin') else 'success')}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Stats
        transactions = data.get('transactions', [])
        total_spent = sum(t['amount'] for t in transactions if t['type'] in ['sent', 'scan', 'recharge', 'bill'])
        total_received = sum(t['amount'] for t in transactions if t['type'] == 'received')
        
        st.markdown("<h4 style='margin-top: 1.5rem;'>Activity Summary</h4>", unsafe_allow_html=True)
        st.metric("Total Spent", f"₹{total_spent:,.0f}")
        st.metric("Total Received", f"₹{total_received:,.0f}")
        st.metric("Transactions", len(transactions))
        st.metric("Current Balance", f"₹{data['balance']:,.0f}")
    
    with col2:
        st.markdown("<h3>Account Information</h3>", unsafe_allow_html=True)
        
        with st.expander("Personal Details", expanded=True):
            col_a, col_b = st.columns(2)
            with col_a:
                st.text_input("Full Name", user['full_name'], disabled=True)
                st.text_input("Username", user['username'], disabled=True)
            with col_b:
                st.text_input("Email", user['email'])
                st.text_input("Phone", user['phone'])
            
            st.text_input("UPI ID", data['user'].get('upi_id', f"{user['username']}@walletx"), disabled=True)
        
        with st.expander("Security Settings"):
            st.checkbox("Enable biometric login", value=True)
            st.checkbox("Transaction notifications", value=True)
            st.checkbox("Promotional offers", value=True)
            
            if st.button("Change Password", use_container_width=True):
                st.info("Password change feature would open here")
        
        with st.expander("Linked Accounts"):
            st.markdown("""
            <div style="display: flex; justify-content: space-between; padding: 1rem; 
                        background: rgba(255,255,255,0.05); border-radius: 8px; margin-bottom: 0.5rem;">
                <div>
                    <div style="color: white; font-weight: 500;">🏦 HDFC Bank</div>
                    <div style="color: #64748b; font-size: 0.8rem;">****4523</div>
                </div>
                <div style="color: #00ff88;">Active</div>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 1rem; 
                        background: rgba(255,255,255,0.05); border-radius: 8px;">
                <div>
                    <div style="color: white; font-weight: 500;">🏦 SBI</div>
                    <div style="color: #64748b; font-size: 0.8rem;">****8912</div>
                </div>
                <div style="color: #00ff88;">Active</div>
            </div>
            """, unsafe_allow_html=True)

# ============================================
# LAYOUT COMPONENTS (UI WRAPPER)
# ============================================

def render_sidebar():
    """Render professional collapsible sidebar navigation"""
    with st.sidebar:
        collapsed = st.session_state.sidebar_collapsed
        
        # Brand header
        st.markdown(f"""
        <div style="text-align: center; padding: 1.5rem 0; border-bottom: 1px solid rgba(255,255,255,0.1);">
            <h2 style="margin: 0; background: linear-gradient(90deg, #00d4ff, #7b2cbf);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                {'💎' if collapsed else '💎 WalletX'}
            </h2>
            {'<p style="color: #a0aec0; font-size: 0.75rem; margin: 0.5rem 0 0 0;">Next-Gen Finance</p>' if not collapsed else ''}
        </div>
        """, unsafe_allow_html=True)
        
        # Toggle button
        col1, col2 = st.columns([1, 1]) if not collapsed else st.columns([1])
        with col1 if not collapsed else col1:
            if st.button("☰" if collapsed else "← Collapse", use_container_width=True, key="toggle_sidebar"):
                st.session_state.sidebar_collapsed = not collapsed
                st.rerun()
        
        # Navigation items - PhonePe Style
        pages = [
            ("Dashboard", "🏠"),
            ("Send / Receive", "💸"),
            ("Services", "📱"),
            ("Contacts", "👥"),
            ("Transactions", "📊"),
            ("Rewards", "🎁"),
            ("AI Insights", "🤖"),
            ("Notifications", "🔔"),
            ("Profile", "👤")
        ]
        
        user = st.session_state.current_user
        if user.get('is_admin'):
            pages.append(("Admin Panel", "⚙️"))
        
        st.markdown('<div style="padding: 1rem 0;">', unsafe_allow_html=True)
        
        for page_nav, icon in pages:
            is_active = st.session_state.page == page_nav
            
            # Create a single full-width button with icon + label
            btn_label = f"{icon} {page_nav}" if not collapsed else icon
            btn_type = "primary" if is_active else "secondary"
            
            if st.button(btn_label, use_container_width=True, key=f"nav_{page_nav}", type=btn_type):
                st.session_state.page = page_nav
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # User mini profile at bottom
        if not collapsed:
            st.markdown(f"""
            <div style="position: absolute; bottom: 0; left: 0; right: 0; padding: 1rem;
                        border-top: 1px solid rgba(255,255,255,0.1); background: rgba(0,0,0,0.3);">
                <div style="display: flex; align-items: center; gap: 0.75rem;">
                    <div style="width: 36px; height: 36px; border-radius: 50%; 
                                background: linear-gradient(135deg, #00d4ff, #7b2cbf);
                                display: flex; align-items: center; justify-content: center;">
                        👤
                    </div>
                    <div style="flex: 1; overflow: hidden;">
                        <p style="margin: 0; color: white; font-weight: 600; font-size: 0.85rem;">
                            {user['full_name'][:20]}
                        </p>
                        <p style="margin: 0; color: #a0aec0; font-size: 0.75rem;">
                            {'Admin' if user.get('is_admin') else 'User'}
                        </p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        if st.button("🚪" if collapsed else "🚪 Logout", use_container_width=True, key="logout_sidebar"):
            logout()

def render_header():
    """Render top header bar with user info, date, and quick actions"""
    user = st.session_state.current_user
    current_date = datetime.now().strftime('%A, %B %d, %Y')
    
    # Get notification count
    notifications = get_user_notifications(user['id'])
    unread_count = len([n for n in notifications if not n.get('read', False)])
    
    # Get wallet count for overview
    wallets = get_user_wallets(user['id'])
    total_balance = sum(w['balance'] * CURRENCIES[w['currency']]['rate'] for w in wallets)
    
    st.markdown(f"""
    <div class="top-header">
        <div class="header-left">
            <div class="header-brand">💎 WalletX</div>
        </div>
        <div class="header-right">
            <div class="header-date">📅 {current_date}</div>
            <div class="header-quick-actions">
                <button class="quick-action-btn" onclick="window.location.href='#send'">💸 Quick Send</button>
                <button class="quick-action-btn" onclick="window.location.href='#request'">📥 Request</button>
            </div>
            <div class="header-user">
                <div class="header-avatar">👤</div>
                <div class="header-info">
                    <span class="header-name">{user['full_name'].split()[0]}</span>
                    <span class="header-status">
                        <span class="status-dot"></span> Online
                    </span>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_overview_cards():
    """Render overview cards row at top of dashboard"""
    user = st.session_state.current_user
    wallets = get_user_wallets(user['id'])
    transactions = get_user_transactions(user['id'], 50)
    requests_data = get_user_requests(user['id'])
    
    # Calculate totals
    total_balance_inr = sum(w['balance'] * CURRENCIES[w['currency']]['rate'] for w in wallets)
    sent_total = sum(t['amount'] * CURRENCIES[t['currency']]['rate'] 
                     for t in transactions if t['sender_id'] == user['id'] and t['status'] == 'completed')
    received_total = sum(t['amount'] * CURRENCIES[t['currency']]['rate'] 
                         for t in transactions if t['receiver_id'] == user['id'] and t['status'] == 'completed')
    pending_requests = len([r for r in requests_data['received'] if r['status'] == 'pending'])
    
    # Overview cards
    st.markdown('<div class="overview-section">', unsafe_allow_html=True)
    cols = st.columns(4)
    
    cards = [
        ("💰", "balance", "Total Balance", f"₹{total_balance_inr:,.0f}", "+12.5%"),
        ("📤", "sent", "Total Sent", f"₹{sent_total:,.0f}", None),
        ("📥", "received", "Total Received", f"₹{received_total:,.0f}", None),
        ("⏳", "pending", "Pending Requests", str(pending_requests), None)
    ]
    
    for i, (icon, icon_class, label, value, change) in enumerate(cards):
        with cols[i]:
            change_html = f'<div class="overview-change {'positive' if change and '+' in change else 'negative'}">{change}</div>' if change else ''
            st.markdown(f"""
            <div class="overview-card">
                <div class="overview-icon {icon_class}">{icon}</div>
                <div class="overview-label">{label}</div>
                <div class="overview-value">{value}</div>
                {change_html}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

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
    
    # Render new professional sidebar
    render_sidebar()
    
    # Render top header bar
    render_header()
    
    # Main content area
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    
    # Render current page - wrap with overview cards for Dashboard
    current_page = st.session_state.page
    
    # Debug: show current page (remove in production)
    # st.write("Debug - Current Page:", current_page)
    
    if current_page == "Dashboard":
        # PhonePe-style Dashboard
        render_phonepe_dashboard()
    elif current_page == "Send / Receive":
        render_phonepe_send_receive()
    elif current_page == "Services":
        render_phonepe_services()
    elif current_page == "Contacts":
        render_phonepe_contacts()
    elif current_page == "Transactions":
        render_phonepe_transaction_history()
    elif current_page == "Rewards":
        render_phonepe_rewards()
    elif current_page == "AI Insights":
        render_phonepe_insights()
    elif current_page == "Notifications":
        render_phonepe_notifications()
    elif current_page == "Profile":
        render_phonepe_profile()
    # Legacy pages - keep for compatibility
    elif current_page == "Wallets":
        render_wallets()
    elif current_page == "Requests":
        render_requests()
    elif current_page == "Analytics":
        render_analytics()
    elif current_page == "Admin Panel":
        render_admin_panel()
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
