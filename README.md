# Intelligent AI-Driven Framework for Fake Account Detection

An advanced machine learning framework for automated detection of fake social media accounts, influence bots, and online scam profiles using behavioral, content, and network analysis.

## Features

### 1. **Behavioral Analysis**
- Post frequency analysis
- Activity timing patterns
- Login patterns and device fingerprints
- User engagement consistency

### 2. **Content Analysis**
- Duplicate content detection
- AI-generated text detection (using language models)
- Sentiment analysis
- Hashtag/URL spam patterns
- Language inconsistency detection

### 3. **Network Analysis**
- Social graph anomaly detection
- Suspicious connection patterns
- Follower-following ratio analysis
- Clustering coefficient analysis
- Community detection

### 4. **Account Metadata Analysis**
- Account age and verification status
- Bio information analysis
- Profile picture analysis (bot vs real)
- Account creation patterns
- Follower growth patterns

## Project Structure

```
fake-account-detector/
├── backend/
│   ├── app.py                 # Flask application entry point
│   ├── config.py              # Configuration settings
│   ├── database.py            # Database initialization
│   ├── modules/
│   │   ├── data_collector.py  # API data collection
│   │   ├── behavioral_analyzer.py
│   │   ├── content_analyzer.py
│   │   ├── network_analyzer.py
│   │   ├── metadata_analyzer.py
│   │   └── detection_engine.py
│   └── routes/
│       ├── __init__.py
│       ├── api_routes.py      # API endpoints
│       └── web_routes.py      # Web interface routes
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── script.js
├── models/
│   └── (trained ML models stored here)
├── data/
│   └── (sample data and datasets)
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Clone/Navigate to project:**
   ```bash
   cd fake-account-detector
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API credentials:**
   - Create `.env` file in root directory
   - Add your API keys (Twitter API, etc.)

5. **Initialize database:**
   ```bash
   python backend/database.py
   ```

6. **Run the application:**
   ```bash
   python backend/app.py
   ```

7. **Access web interface:**
   - Open `http://localhost:5000` in your browser

## Usage

### API Endpoints

- `POST /api/analyze` - Analyze an account
- `GET /api/results/<account_id>` - Get analysis results
- `POST /api/batch` - Batch analysis
- `GET /api/stats` - Get detection statistics

### Web Interface

1. Enter social media handle (Twitter, Instagram, etc.)
2. Select analysis type (Quick, Deep, etc.)
3. View comprehensive report with:
   - Risk score (0-100)
   - Analysis breakdown
   - Recommendation (Real/Fake/Suspicious)
   - Detailed metrics

## Technologies Used

- **Backend:** Python, Flask
- **Database:** SQLite/PostgreSQL
- **ML/Analytics:** scikit-learn, pandas, numpy
- **Frontend:** HTML, CSS, JavaScript
- **APIs:** Twitter API, Instagram API

## Future Enhancements

- [ ] Deep learning models (LSTM, CNN)
- [ ] Real-time monitoring
- [ ] Dashboard with visualization
- [ ] More social platforms (TikTok, YouTube)
- [ ] Blockchain integration for verification

## License

MIT License

## Contact

For questions or collaboration, reach out!
