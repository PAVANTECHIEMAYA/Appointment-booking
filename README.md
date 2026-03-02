# 🤖 Smart Appointment Assistant

A modern, AI-powered appointment booking system with Google Calendar integration and dual interface (button-based + chat-based).

## ✨ Features

- **📅 Google Calendar Integration** - Real-time availability checking and booking
- **📧 Gmail API Integration** - Automated email confirmations and calendar invites
- **🎯 Dual Interface** - Both button-based UI and text-based chat
- **🔐 OAuth2 Authentication** - Secure Google authentication without passwords
- **📱 Mobile Friendly** - Responsive design for all devices
- **🌍 IST Timezone Support** - Optimized for Indian Standard Time
- **🐳 Docker Ready** - Containerized for easy deployment
- **☁️ Cloud Run Compatible** - Ready for Google Cloud deployment

## 🚀 Quick Start

### Prerequisites

1. **Google Cloud Project** with enabled APIs:
   - Google Calendar API
   - Gmail API

2. **OAuth2 Credentials**:
   - Create `credentials.json` from Google Cloud Console
   - Download OAuth2 client credentials

3. **Python Environment**:
   ```bash
   python -m venv .venv311
   .venv311\Scripts\activate  # Windows
   source .venv311/bin/activate  # Linux/Mac
   ```

### Installation

1. **Clone and Install**:
   ```bash
   git clone <repository-url>
   cd appointment_bot
   pip install -r requirements.txt
   ```

2. **Environment Setup**:
   ```bash
   cp .env.example .env
   # Edit .env with your email address
   ```

3. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

## 📋 Configuration

### Environment Variables (.env)

```env
EMAIL_ADDRESS=your@gmail.com
```

### Google OAuth2 Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable **Google Calendar API** and **Gmail API**
4. Create OAuth2 credentials (Desktop app)
5. Download `credentials.json` to project root

### First Run

- The app will automatically open your browser for Google authentication
- Grant permissions for Calendar and Gmail access
- Tokens will be saved as `token.json` for future use

## 🎯 How It Works

### User Flow

1. **Auto-Display Available Days** - Shows next 7 days with availability
2. **Select Date** - Click on available date buttons
3. **Select Time** - Choose from available time slots (9 AM - 5 PM IST)
4. **Enter Email** - Provide email for confirmation
5. **Book Appointment** - Automatic calendar event + email confirmation

### Booking Features

- **Real-time Availability** - Checks Google Calendar for conflicts
- **Calendar Events** - Creates events with client as attendee
- **Email Confirmations** - Professional booking confirmations
- **Timezone Handling** - IST-based scheduling with UTC conversion

## 🛠️ Project Structure

```
appointment_bot/
├── app.py              # Main Streamlit application
├── agent.py            # Chat logic and booking flow
├── auth_utils.py       # Unified Google OAuth2 authentication
├── calendar_utils.py   # Google Calendar integration
├── email_invite.py     # Gmail API for email sending
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
├── .env.example       # Environment variables template
├── credentials.json   # Google OAuth2 credentials (local only)
└── token.json         # Authentication tokens (auto-generated)
```

## � Docker Deployment

### Build and Run

```bash
# Build image
docker build -t appointment-bot .

# Run container
docker run -p 8501:8080 appointment-bot
```

### Google Cloud Run

```bash
# Build and push
gcloud builds submit --tag gcr.io/PROJECT-ID/appointment-bot

# Deploy
gcloud run deploy appointment-bot --image gcr.io/PROJECT-ID/appointment-bot --platform managed
```

## 📱 Usage Examples

### Button Interface
- Click "Show Available Days"
- Select date from available options
- Choose time slot
- Enter email and book

### Chat Interface
- Type `available` to see available days
- Type `2026-03-06` to see times for that date
- Type `book 2026-03-06 10:00` to book a slot
- Provide email when prompted

## 🔧 Development

### Running Tests

```bash
# Test calendar integration
python test_calendar.py

# Run Streamlit in development
streamlit run app.py --server.port 8501
```

### Code Structure

- **`app.py`** - Streamlit UI and state management
- **`agent.py`** - Business logic and user interactions
- **`auth_utils.py`** - Shared authentication for Calendar + Gmail
- **`calendar_utils.py`** - Google Calendar API operations
- **`email_invite.py`** - Gmail API for sending confirmations

## �️ Security

- **OAuth2 Authentication** - No passwords stored
- **Environment Variables** - Sensitive data in `.env`
- **Token Management** - Auto-refresh of Google tokens
- **Git Protected** - `.gitignore` excludes sensitive files

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

1. **"invalid_scope" Error**:
   - Delete `token.json` and re-authenticate
   - Ensure both Calendar and Gmail APIs are enabled

2. **Authentication Failed**:
   - Check `credentials.json` is correct
   - Verify OAuth2 consent screen is configured

3. **No Available Slots**:
   - Check calendar permissions
   - Verify timezone settings (IST)

4. **Email Not Sending**:
   - Ensure Gmail API is enabled
   - Check email address in `.env`

### Support

For issues and questions:
- Check the troubleshooting section
- Review the Google Cloud Console setup
- Verify all API permissions are correctly configured

---
 
**Built with ❤️ using Streamlit, Google Calendar API, and Gmail API**
