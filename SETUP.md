# Setup Instructions for Fake Account Detection System

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Create Virtual Environment

```bash
cd fake-account-detector
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your API credentials:
   - Twitter API credentials (get from https://developer.twitter.com)
   - Other platform credentials as needed

### Step 4: Initialize Database

```bash
python -c "from backend.app import app, db; db.create_all()"
```

### Step 5: Run the Application

```bash
python backend/app.py
```

The application will start on `http://localhost:5000`

## API Endpoints

### 1. Health Check
- **URL**: `/api/health`
- **Method**: GET
- **Response**: Health status and timestamp

### 2. Analyze Single Account
- **URL**: `/api/analyze`
- **Method**: POST
- **Body**:
  ```json
  {
    "username": "account_username",
    "platform": "twitter",
    "analysis_type": "FULL"
  }
  ```
- **Response**: Complete analysis report with scores and recommendations

### 3. Get Analysis Results
- **URL**: `/api/results/<account_id>`
- **Method**: GET
- **Response**: Detailed analysis results for a specific account

### 4. Batch Analysis
- **URL**: `/api/batch`
- **Method**: POST
- **Body**:
  ```json
  {
    "accounts": [
      {"username": "user1", "platform": "twitter"},
      {"username": "user2", "platform": "twitter"}
    ]
  }
  ```
- **Response**: Analysis results for multiple accounts

### 5. Statistics
- **URL**: `/api/stats`
- **Method**: GET
- **Response**: System statistics including total analyses, accounts, and average risk scores

## Analysis Components

### 1. Behavioral Analysis (25% weight)
- Posting frequency patterns
- Activity timing consistency
- Engagement rate analysis
- Rapid growth detection
- Account inactivity patterns

### 2. Content Analysis (25% weight)
- Duplicate content detection
- Sentiment analysis
- Spam keyword detection
- Language consistency
- URL/hashtag spam patterns

### 3. Network Analysis (25% weight)
- Follower/following ratios
- Bot follower detection
- Follower growth anomalies
- Network clustering patterns
- Suspicious connection patterns

### 4. Metadata Analysis (25% weight)
- Bio quality assessment
- Account age verification
- Profile image validation
- Display name analysis
- Verification status check

## Classification Results

- **REAL**: Account appears legitimate (risk < 30%)
- **LIKELY_REAL**: Minor suspicious indicators (30% - 50%)
- **SUSPICIOUS**: Multiple suspicious indicators present (50% - 70%)
- **BOT**: Account is likely automated (70% - 80%)
- **SCAM**: Account shows scam characteristics (80% - 85%)
- **FAKE**: Account appears forged/fake (85% - 90%)
- **HIGHLY_SUSPICIOUS**: Multiple severe indicators (> 90%)

## Risk Score Interpretation

- **0-30%**: Low risk - Account appears legitimate
- **30-50%**: Low-Medium risk - Minor concerns
- **50-70%**: Medium-High risk - Significant concerns
- **70-85%**: High risk - Account likely inauthentic
- **85-100%**: Critical risk - Account almost certainly fake/bot

## Project Structure

```
fake-account-detector/
├── backend/
│   ├── app.py                    # Flask application
│   ├── config.py                 # Configuration
│   ├── database.py               # Database models
│   ├── modules/
│   │   ├── data_collector.py     # Data collection
│   │   ├── behavioral_analyzer.py # Behavior analysis
│   │   ├── content_analyzer.py   # Content analysis
│   │   ├── network_analyzer.py   # Network analysis
│   │   ├── metadata_analyzer.py  # Metadata analysis
│   │   └── detection_engine.py   # Main detection engine
│   └── routes/                   # API routes (optional)
├── frontend/
│   ├── index.html                # Web interface
│   ├── css/
│   │   └── styles.css            # Styling
│   └── js/
│       └── script.js             # Frontend logic
├── models/                       # ML models (placeholder)
├── data/                         # Data storage
├── requirements.txt              # Python dependencies
├── README.md                     # Documentation
├── SETUP.md                      # This file
└── .env.example                  # Environment template
```

## Troubleshooting

### Issue: "No module named 'tweepy'"
**Solution**: Run `pip install -r requirements.txt` again

### Issue: "Database is locked"
**Solution**: Delete `detector.db` and reinitialize:
```bash
python -c "from backend.app import app, db; db.create_all()"
```

### Issue: "Connection error to API"
**Solution**: 
- Check your API credentials in `.env`
- Verify internet connection
- Check API rate limits

### Issue: Port 5000 is already in use
**Solution**: Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## Advanced Configuration

### Custom Analysis Weights
Edit `backend/config.py`:
```python
ANALYSIS_WEIGHTS = {
    'behavioral': 0.30,  # Increase behavioral weight
    'content': 0.20,
    'network': 0.30,
    'metadata': 0.20
}
```

### Adjust Thresholds
Edit `backend/modules/detection_engine.py`:
```python
self.thresholds = {
    'bot': 0.65,        # Lower threshold for bot detection
    'scam': 0.78,
    'fake': 0.70
}
```

## Deployment

### Using Gunicorn (Production)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
```

### Using Docker
Create `Dockerfile`:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "backend/app.py"]
```

Build and run:
```bash
docker build -t fake-detector .
docker run -p 5000:5000 fake-detector
```

## Testing

Run sample analysis:
```bash
python -c "
from backend.app import app
from backend.modules.detection_engine import DetectionEngine
from backend.config import TWITTER_API_KEYS

engine = DetectionEngine(TWITTER_API_KEYS)
result = engine.analyze_account('testuser')
print(f'Classification: {result[\"classification\"]}')
print(f'Risk Score: {result[\"overall_risk_score\"]}')
"
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## Performance Optimization Tips

1. **Cache Results**: Store previous analyses to avoid re-analyzing
2. **Batch Processing**: Use batch endpoints for multiple accounts
3. **Async Processing**: Consider celery for long-running analyses
4. **Database Indexing**: Add indexes on frequently queried fields

## Support & Documentation

- Check README.md for general info
- API responses include detailed error messages
- Each analyzer module has inline documentation
- See config.py for adjustable parameters

## Legal & Ethical Use

- Respect platform ToS and API usage policies
- Don't use for harassment or harassment detection
- Respect user privacy
- Report actual scams/bots to platforms
- Use results responsibly

## License

MIT License - See LICENSE file for details

Happy analyzing! 🕵️
