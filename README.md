# Recovery Aid Finder 🏥

A smart, user-friendly recovery assistant powered by AI that helps fitness enthusiasts understand and recover from minor injuries effectively.

## 🎯 Overview

Recovery Aid Finder provides personalized, evidence-based recovery recommendations for fitness-related injuries. It combines structured symptom collection with AI-powered analysis to deliver immediate, actionable advice.

### Key Features

- **Multi-step Assessment**: Intuitive questionnaire with progress tracking
- **AI-Powered Recommendations**: Personalized recovery advice using GPT-4
- **Red Flag Detection**: Identifies symptoms requiring professional medical attention
- **Evidence-Based**: Follows modern recovery frameworks (PEACE & LOVE protocol)
- **Freemium Model**: Free first assessment, premium for unlimited access
- **Professional Design**: Modern UI with gradient backgrounds and smooth interactions

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/recovery-aid-app.git
   cd recovery-aid-app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory (copy from `.env.example`):
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   
   Navigate to `http://localhost:8501`

## 📁 Project Structure

```
recovery-aid-app/
├── app.py                      # Main entry point
├── config.py                   # Configuration management
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .env                       # Your environment variables (create this)
├── models/
│   ├── __init__.py
│   └── user_input.py          # Data models (UserSymptoms, RecoveryAdvice)
├── utils/
│   ├── __init__.py
│   ├── session_manager.py      # Session state management
│   ├── validators.py           # Input validation
│   └── ai_handler.py           # OpenAI API integration
├── pages/
│   ├── 1_🏠_Landing.py        # Landing page
│   ├── 2_📋_Assessment.py     # Multi-step questionnaire
│   ├── 3_✅_Results.py         # Recovery recommendations
│   └── 4_💳_Payment.py         # Payment/upgrade page
├── components/                 # Reusable UI components (future)
└── data/                      # Recovery protocols database (future)
```

## 🔧 Configuration

### Environment Variables

All configuration is managed through the `.env` file:

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes | - |
| `OPENAI_MODEL` | GPT model to use | No | `gpt-4` |
| `OPENAI_MAX_TOKENS` | Maximum response length | No | `1200` |
| `OPENAI_TEMPERATURE` | Response creativity (0-1) | No | `0.7` |
| `ENVIRONMENT` | development/production | No | `development` |
| `ENABLE_PAYMENT` | Enable payment features | No | `false` |

### App Constants

Edit `config.py` to modify:
- Body part options
- Pain type categories
- Relief methods
- Red flag symptoms
- Free assessment limit

## 🎨 Usage

### User Flow

1. **Landing Page** → Explains benefits and value proposition
2. **Assessment** → 5-screen questionnaire collecting symptom data
3. **Results** → AI-generated recovery recommendations
4. **Payment** → Upgrade prompt after free assessment limit

### For Developers

#### Adding New Body Parts

Edit `config.py`:
```python
BODY_PARTS = [
    "Your New Body Part",
    # ... existing parts
]
```

#### Modifying AI Prompts

Edit `utils/ai_handler.py` → `build_system_prompt()` function

#### Customizing UI

Modify CSS in each page file's `st.markdown()` sections

## 🧪 Testing

### Manual Testing Checklist

1. **Complete user flow**
   - Start from landing page
   - Complete full assessment
   - Verify AI response
   - Test payment page

2. **Edge cases**
   - Minimal input (required fields only)
   - Maximum text input
   - Red flag detection
   - API failure handling

3. **Session management**
   - Back/forward navigation
   - Data persistence
   - Multiple assessments

### Running in Development Mode

Set in `.env`:
```
ENVIRONMENT=development
```

This enables:
- Detailed error messages
- Payment bypass button
- Additional debugging info

## 🚀 Deployment

### Streamlit Cloud (Recommended)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Add secrets (Settings → Secrets):
   ```toml
   OPENAI_API_KEY = "your_api_key_here"
   ENVIRONMENT = "production"
   ```
5. Deploy!

### Other Platforms

- **Heroku**: Use Procfile with `web: streamlit run app.py`
- **AWS/GCP**: Deploy as container with Dockerfile
- **Self-hosted**: Run with systemd service

## 🔐 Security Notes

- **Never commit `.env` file** (already in `.gitignore`)
- **Use environment variables** for all sensitive data
- **Validate user input** (sanitization in `validators.py`)
- **Rate limit API calls** (implement if scaling)
- **HTTPS only in production**

## 📊 Future Enhancements

- [ ] Progress tracking across multiple assessments
- [ ] PDF report download
- [ ] Exercise demonstration videos
- [ ] User accounts and history
- [ ] Stripe payment integration
- [ ] Analytics dashboard
- [ ] Multi-language support
- [ ] Mobile app version

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## ⚖️ Medical Disclaimer

This application provides general fitness recovery information and is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or qualified health provider with any questions regarding a medical condition.

## 📧 Support

- **Email**: support@recoveryaid.com
- **Issues**: [GitHub Issues](https://github.com/yourusername/recovery-aid-app/issues)
- **Documentation**: [Wiki](https://github.com/yourusername/recovery-aid-app/wiki)

## 🙏 Acknowledgments

- OpenAI for GPT-4 API
- Streamlit for the amazing framework
- Physiotherapy community for evidence-based guidelines

---

Made with ❤️ for fitness enthusiasts worldwide
