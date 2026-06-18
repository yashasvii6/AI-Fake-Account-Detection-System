#!/usr/bin/env python
"""
Populate test data for the Fake Account Detection System
This script adds sample analyses to verify the stats dashboard works
"""

import sys
import os

# Add backend to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

# Import from backend modules
from backend.app import app, db
from backend.database import Account, Analysis
from datetime import datetime, timedelta
import random

# Test data
TEST_ACCOUNTS = [
    {
        'username': 'test_user_1',
        'display_name': 'Test User 1',
        'platform': 'twitter',
        'followers': 1500,
        'following': 800,
        'posts': 250,
        'verified': False,
    },
    {
        'username': 'test_bot_account',
        'display_name': 'Bot Account',
        'platform': 'twitter',
        'followers': 50000,
        'following': 40000,
        'posts': 5000,
        'verified': False,
    },
    {
        'username': 'test_fake_profile',
        'display_name': 'Fake Profile',
        'platform': 'instagram',
        'followers': 2000,
        'following': 1200,
        'posts': 150,
        'verified': False,
    },
    {
        'username': 'test_legitimate_user',
        'display_name': 'Legitimate User',
        'platform': 'twitter',
        'followers': 5000,
        'following': 2000,
        'posts': 800,
        'verified': True,
    },
]

def populate_test_data():
    """Add test data to the database"""
    with app.app_context():
        print("🔄 Populating test data...")
        print(f"  📁 Database: {app.config.get('SQLALCHEMY_DATABASE_URI')}")
        print(f"  📍 Instance path: {app.instance_path}")
        
        # Create tables if they don't exist
        db.create_all()
        
        # Clear existing test data
        try:
            Account.query.filter(Account.username.startswith('test_')).delete()
            db.session.commit()
        except Exception as e:
            print(f"  Note: {e}")
            db.session.rollback()
        
        for idx, account_data in enumerate(TEST_ACCOUNTS):
            print(f"\n📊 Creating account: {account_data['username']}")
            
            # Create account
            account = Account(
                platform=account_data['platform'],
                username=account_data['username'],
                display_name=account_data['display_name'],
                followers_count=account_data['followers'],
                following_count=account_data['following'],
                posts_count=account_data['posts'],
                is_verified=account_data['verified'],
                bio="Test account for demonstration"
            )
            db.session.add(account)
            db.session.flush()
            
            # Create 2-3 analyses per account
            num_analyses = random.randint(2, 3)
            for i in range(num_analyses):
                # Generate different scores based on account type
                if 'bot' in account_data['username'].lower():
                    behavioral_score = random.uniform(0.7, 0.95)
                    overall_risk = random.uniform(0.75, 0.95)
                    classification = 'BOT'
                elif 'fake' in account_data['username'].lower():
                    behavioral_score = random.uniform(0.6, 0.85)
                    overall_risk = random.uniform(0.65, 0.85)
                    classification = 'FAKE'
                elif 'legitimate' in account_data['username'].lower():
                    behavioral_score = random.uniform(0.05, 0.25)
                    overall_risk = random.uniform(0.05, 0.25)
                    classification = 'REAL'
                else:
                    behavioral_score = random.uniform(0.3, 0.6)
                    overall_risk = random.uniform(0.3, 0.6)
                    classification = random.choice(['REAL', 'FAKE', 'BOT'])
                
                analysis = Analysis(
                    account_id=account.id,
                    behavioral_score=behavioral_score,
                    content_score=random.uniform(0.0, 0.8),
                    network_score=random.uniform(0.0, 0.8),
                    metadata_score=random.uniform(0.0, 0.8),
                    overall_risk_score=overall_risk,
                    is_bot_probability=random.uniform(0.0, 1.0),
                    is_fake_probability=random.uniform(0.0, 1.0),
                    is_scam_probability=random.uniform(0.0, 0.5),
                    classification=classification,
                    confidence=random.uniform(0.7, 0.99),
                    analysis_type='FULL',
                    analysis_details={
                        'sample': 'test_data',
                        'category': account_data['username']
                    },
                    recommendations='This is a test account for demonstration.',
                    created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
                )
                db.session.add(analysis)
                print(f"  ✓ Analysis {i+1}: {classification} (Risk: {overall_risk:.1%})")
        
        db.session.commit()
        print("\n✅ Test data populated successfully!\n")
        
        # Display summary
        total_accounts = Account.query.count()
        total_analyses = Analysis.query.count()
        avg_risk = db.session.query(db.func.avg(Analysis.overall_risk_score)).scalar() or 0
        
        print(f"📈 Summary:")
        print(f"   Total Accounts: {total_accounts}")
        print(f"   Total Analyses: {total_analyses}")
        print(f"   Average Risk Score: {avg_risk:.1%}")

if __name__ == '__main__':
    populate_test_data()
