#!/usr/bin/env python
"""
Test script for Fake Account Detection System
Verifies installation and basic functionality
"""

import sys
import json
from datetime import datetime

def test_imports():
    """Test if all required modules can be imported"""
    print("=" * 60)
    print("TESTING IMPORTS")
    print("=" * 60)
    
    modules_to_test = [
        ('flask', 'Flask'),
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('sklearn', 'Scikit-learn'),
        ('tweepy', 'Tweepy'),
    ]
    
    all_good = True
    for module_name, display_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {display_name}: OK")
        except ImportError as e:
            print(f"✗ {display_name}: FAILED - {e}")
            all_good = False
    
    return all_good

def test_backend_modules():
    """Test if backend modules can be imported"""
    print("\n" + "=" * 60)
    print("TESTING BACKEND MODULES")
    print("=" * 60)
    
    try:
        from backend.config import Config, ANALYSIS_WEIGHTS
        print("✓ Config module: OK")
        print(f"  Analysis weights: {ANALYSIS_WEIGHTS}")
    except Exception as e:
        print(f"✗ Config module: FAILED - {e}")
        return False
    
    try:
        from backend.modules.behavioral_analyzer import BehavioralAnalyzer
        print("✓ Behavioral Analyzer: OK")
    except Exception as e:
        print(f"✗ Behavioral Analyzer: FAILED - {e}")
        return False
    
    try:
        from backend.modules.content_analyzer import ContentAnalyzer
        print("✓ Content Analyzer: OK")
    except Exception as e:
        print(f"✗ Content Analyzer: FAILED - {e}")
        return False
    
    try:
        from backend.modules.network_analyzer import NetworkAnalyzer
        print("✓ Network Analyzer: OK")
    except Exception as e:
        print(f"✗ Network Analyzer: FAILED - {e}")
        return False
    
    try:
        from backend.modules.metadata_analyzer import MetadataAnalyzer
        print("✓ Metadata Analyzer: OK")
    except Exception as e:
        print(f"✗ Metadata Analyzer: FAILED - {e}")
        return False
    
    try:
        from backend.modules.detection_engine import DetectionEngine
        print("✓ Detection Engine: OK")
    except Exception as e:
        print(f"✗ Detection Engine: FAILED - {e}")
        return False
    
    return True

def test_sample_analysis():
    """Run a sample analysis to test the system"""
    print("\n" + "=" * 60)
    print("TESTING SAMPLE ANALYSIS")
    print("=" * 60)
    
    try:
        from backend.modules.detection_engine import DetectionEngine
        from backend.config import TWITTER_API_KEYS
        
        engine = DetectionEngine(TWITTER_API_KEYS)
        print("✓ Detection Engine initialized: OK")
        
        # Run analysis (will use mock data)
        print("\nRunning sample analysis on 'testuser'...")
        result = engine.analyze_account('testuser')
        
        if result['status'] == 'success':
            print("✓ Analysis completed: OK")
            
            # Display results
            print("\nSample Analysis Results:")
            print(f"  Username: {result['account_data']['username']}")
            print(f"  Classification: {result['classification']}")
            print(f"  Overall Risk Score: {result['scores']['overall_risk']:.1%}")
            print(f"  Behavioral Score: {result['scores']['behavioral']:.1%}")
            print(f"  Content Score: {result['scores']['content']:.1%}")
            print(f"  Network Score: {result['scores']['network']:.1%}")
            print(f"  Metadata Score: {result['scores']['metadata']:.1%}")
            
            return True
        else:
            print(f"✗ Analysis failed: {result.get('error')}")
            return False
            
    except Exception as e:
        print(f"✗ Sample analysis failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_database():
    """Test database initialization"""
    print("\n" + "=" * 60)
    print("TESTING DATABASE")
    print("=" * 60)
    
    try:
        from backend.app import app, db
        
        with app.app_context():
            db.create_all()
            print("✓ Database creation: OK")
            
            # Check models
            from backend.database import Account, Analysis
            print("✓ Database models: OK")
            
            # Count records
            account_count = Account.query.count()
            analysis_count = Analysis.query.count()
            print(f"  Accounts: {account_count}")
            print(f"  Analyses: {analysis_count}")
            
            return True
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False

def test_app():
    """Test Flask app can be created"""
    print("\n" + "=" * 60)
    print("TESTING FLASK APP")
    print("=" * 60)
    
    try:
        from backend.app import app
        print("✓ Flask app creation: OK")
        
        # Test client
        client = app.test_client()
        print("✓ Test client creation: OK")
        
        # Test health endpoint
        response = client.get('/api/health')
        if response.status_code == 200:
            print("✓ Health endpoint: OK")
            data = response.get_json()
            print(f"  Service: {data.get('service')}")
            return True
        else:
            print(f"✗ Health endpoint returned: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"✗ Flask app test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║                   SYSTEM TEST SUITE                           ║")
    print("║              Fake Account Detection System                    ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    
    results = {
        'Imports': test_imports(),
        'Backend Modules': test_backend_modules(),
        'Database': test_database(),
        'Flask App': test_app(),
        'Sample Analysis': test_sample_analysis(),
    }
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{test_name}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ ALL TESTS PASSED!")
        print("\nYour Fake Account Detection System is ready!")
        print("Start the application with: python backend/app.py")
        print("Then open: http://localhost:5000")
        return 0
    else:
        print("✗ SOME TESTS FAILED")
        print("\nPlease fix the issues above and run tests again.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
