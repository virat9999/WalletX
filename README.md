# 💎 WalletX - AI-Powered Digital Finance Simulation Platform

A premium fintech web application built with Streamlit featuring advanced digital wallet management, AI-powered fraud detection, and comprehensive financial analytics.

![WalletX Preview](https://img.shields.io/badge/WalletX-Fintech%20Platform-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red?style=for-the-badge&logo=streamlit)

## ✨ Features

### 🔐 Authentication System
- Secure user registration and login
- Session management with persistent state
- Demo accounts for testing

### 👛 Smart Wallet System
- Multiple wallets per user
- Multi-currency support (INR, BTC, ETH)
- Real-time balance updates
- Unique wallet ID generation

### 💸 Transaction Engine
- Send/receive money between users
- Wallet-to-wallet transfers
- Automatic balance validation
- Unique transaction IDs with timestamps
- Transaction categorization

### 🤖 AI Fraud Detection (Simulated)
- Real-time fraud scoring
- High-value transaction alerts
- Rapid transfer detection
- Flagged user monitoring

### 📨 Request System
- Send payment requests
- Accept/reject requests
- Expiry tracking

### 📊 Dashboard & Analytics
- Total balance aggregation
- Spending trends visualization
- Monthly transaction charts
- Category-based analysis
- AI-powered insights

### 📱 QR Code System
- Generate wallet QR codes
- Simulate QR scanning

### 🔔 Notification Center
- Real-time notifications
- Success/Warning/Info types
- Read/unread tracking

### 📈 Admin Panel
- User management
- Transaction monitoring
- Fraud detection dashboard
- System statistics

## 🎨 UI/UX Highlights

- **Premium Dark Fintech Theme**: Black, deep blue, neon gradients
- **Glassmorphism Design**: Frosted glass cards with blur effects
- **Neon Accents**: Cyan (#00d4ff) and purple (#7b2cbf) gradients
- **Smooth Animations**: Hover effects, loading spinners
- **Responsive Layout**: Card-based grid system
- **Custom Scrollbar**: Gradient themed scrollbar

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd WalletX
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser:**
   The app will automatically open at `http://localhost:8501`

## 🔑 Demo Accounts

| Username | Password | Role | Description |
|----------|----------|------|-------------|
| `rahul_sharma` | `rahul123` | User | Standard user with INR, BTC, ETH wallets |
| `priya_patel` | `priya123` | User | Standard user with INR, BTC wallets |
| `admin` | `admin123` | Admin | System administrator access |
| `amit_kumar` | `amit123` | User | Flagged account for demo |

## 📁 Project Structure

```
WalletX/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── data/                 # JSON data storage
    ├── users.json        # User accounts
    ├── wallets.json      # Wallet data
    ├── transactions.json # Transaction records
    ├── requests.json     # Payment requests
    ├── notifications.json # User notifications
    └── activity.json     # Activity logs
```

## 💡 Usage Guide

### For Users
1. **Login**: Use demo credentials or register a new account
2. **Dashboard**: View balance summary, quick actions, and recent activity
3. **Wallets**: Manage multiple currency wallets
4. **Send/Receive**: Transfer funds using wallet IDs or QR codes
5. **Requests**: Send and respond to payment requests
6. **Analytics**: View spending patterns and insights

### For Admins
1. Access the **Admin Panel** from the sidebar
2. View all users, wallets, and transactions
3. Monitor flagged transactions and suspicious activity
4. Review system statistics

## 🎨 Design System

### Colors
- **Primary**: `#00d4ff` (Cyan)
- **Secondary**: `#7b2cbf` (Purple)
- **Background**: `#0a0e27` to `#0d1235` (Dark gradient)
- **Success**: `#00ff88`
- **Warning**: `#ffc107`
- **Danger**: `#ff4757`

### Typography
- Headers: Gradient text with bold weight
- Body: Light gray (#a0aec0) for readability
- Monospace: Wallet IDs use Courier New

## 🔒 Security Notes

> **⚠️ Important**: This is a simulation platform for demonstration purposes only.
> 
> - Passwords are stored in plain text (not for production)
> - No real blockchain integration
> - JSON file storage (not for production scale)
> - Simulated AI fraud detection

## 🛠️ Technologies Used

- **Streamlit**: Web application framework
- **Plotly**: Interactive charts and visualizations
- **Pandas**: Data manipulation
- **Pillow**: Image processing for QR codes
- **qrcode**: QR code generation
- **JSON**: Local data persistence

## 📝 License

This project is for educational and demonstration purposes.

## 🙏 Credits

Built with ❤️ using Streamlit and modern Python libraries.
