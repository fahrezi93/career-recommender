"""
Example script to demonstrate the Career Recommendation System
"""

import json
import requests
from typing import Dict, Any

def example_user_profiles():
    """Define example user profiles for testing"""
    
    # Profile 1: Strong in frontend development
    frontend_profile = {
        "academic_scores": {
            "algoritma": 80,
            "basis_data": 65,
            "jaringan": 60,
            "matematika": 70,
            "sistem_informasi": 75
        },
        "academic_confidence": {
            "algoritma": 0.8,
            "basis_data": 0.6,
            "jaringan": 0.5,
            "matematika": 0.7,
            "sistem_informasi": 0.7
        },
        "skill_ratings": {
            "c_pemrograman_web": 4.5,
            "c_desain_ui": 4.0,
            "c_backend_dev": 2.5,
            "c_data_analysis": 2.0,
            "c_mobile_dev": 3.0,
            "c_devops": 2.0,
            "c_ai_ml": 1.5,
            "c_cyber_security": 1.5
        },
        "skill_confidence": {
            "c_pemrograman_web": 0.9,
            "c_desain_ui": 0.8,
            "c_backend_dev": 0.5,  
            "c_data_analysis": 0.4,
            "c_mobile_dev": 0.6,
            "c_devops": 0.3,
            "c_ai_ml": 0.3,
            "c_cyber_security": 0.3
        },
        "interest_ratings": {
            "c_kreativitas": 4.5,
            "c_komunikasi": 4.0,
            "c_analitis": 3.5,
            "c_problem_solving": 4.0,
            "c_detail_oriented": 4.2,
            "c_leadership": 3.0
        },
        "interest_confidence": {
            "c_kreativitas": 0.9,
            "c_komunikasi": 0.8,
            "c_analitis": 0.7,
            "c_problem_solving": 0.8,
            "c_detail_oriented": 0.8,
            "c_leadership": 0.6
        }
    }
    
    # Profile 2: Strong in data science
    data_science_profile = {
        "academic_scores": {
            "algoritma": 90,
            "basis_data": 88,
            "jaringan": 65,
            "matematika": 95,
            "sistem_informasi": 80
        },
        "academic_confidence": {
            "algoritma": 0.9,
            "basis_data": 0.9,
            "jaringan": 0.6,
            "matematika": 0.95,
            "sistem_informasi": 0.8
        },
        "skill_ratings": {
            "c_pemrograman_web": 2.5,
            "c_desain_ui": 1.5,
            "c_backend_dev": 3.0,
            "c_data_analysis": 4.8,
            "c_mobile_dev": 1.0,
            "c_devops": 2.5,
            "c_ai_ml": 4.5,
            "c_cyber_security": 2.0
        },
        "skill_confidence": {
            "c_pemrograman_web": 0.5,
            "c_desain_ui": 0.3,
            "c_backend_dev": 0.6,
            "c_data_analysis": 0.95,
            "c_mobile_dev": 0.2,
            "c_devops": 0.5,
            "c_ai_ml": 0.9,
            "c_cyber_security": 0.4
        },
        "interest_ratings": {
            "c_kreativitas": 2.5,
            "c_komunikasi": 3.5,
            "c_analitis": 4.8,
            "c_problem_solving": 4.7,
            "c_detail_oriented": 4.5,
            "c_leadership": 3.2
        },
        "interest_confidence": {
            "c_kreativitas": 0.5,
            "c_komunikasi": 0.7,
            "c_analitis": 0.95,
            "c_problem_solving": 0.9,
            "c_detail_oriented": 0.9,
            "c_leadership": 0.6
        }
    }
    
    # Profile 3: Well-rounded fullstack profile
    fullstack_profile = {
        "academic_scores": {
            "algoritma": 85,
            "basis_data": 82,
            "jaringan": 75,
            "matematika": 78,
            "sistem_informasi": 85
        },
        "academic_confidence": {
            "algoritma": 0.8,
            "basis_data": 0.8,
            "jaringan": 0.7,
            "matematika": 0.7,
            "sistem_informasi": 0.8
        },
        "skill_ratings": {
            "c_pemrograman_web": 4.2,
            "c_desain_ui": 3.5,
            "c_backend_dev": 4.0,
            "c_data_analysis": 3.0,
            "c_mobile_dev": 3.2,
            "c_devops": 3.8,
            "c_ai_ml": 2.5,
            "c_cyber_security": 2.8
        },
        "skill_confidence": {
            "c_pemrograman_web": 0.85,
            "c_desain_ui": 0.7,
            "c_backend_dev": 0.8,
            "c_data_analysis": 0.6,
            "c_mobile_dev": 0.65,
            "c_devops": 0.75,
            "c_ai_ml": 0.5,
            "c_cyber_security": 0.55
        },
        "interest_ratings": {
            "c_kreativitas": 3.8,
            "c_komunikasi": 4.2,
            "c_analitis": 4.0,
            "c_problem_solving": 4.5,
            "c_detail_oriented": 4.0,
            "c_leadership": 4.0
        },
        "interest_confidence": {
            "c_kreativitas": 0.8,
            "c_komunikasi": 0.85,
            "c_analitis": 0.8,
            "c_problem_solving": 0.9,
            "c_detail_oriented": 0.8,
            "c_leadership": 0.8
        }
    }
    
    return {
        "frontend": frontend_profile,
        "data_science": data_science_profile,
        "fullstack": fullstack_profile
    }

def test_recommendations(base_url: str = "http://localhost:8000"):
    """Test the recommendation system with example profiles"""
    
    profiles = example_user_profiles()
    
    print("🚀 Testing Career Recommendation System")
    print("=" * 50)
    
    for profile_name, profile_data in profiles.items():
        print(f"\n📊 Testing {profile_name.upper()} Profile")
        print("-" * 30)
        
        try:
            # Get recommendations
            response = requests.post(f"{base_url}/recommend", json=profile_data)
            
            if response.status_code == 200:
                recommendations = response.json()
                
                print(f"✅ Top 3 Career Recommendations:")
                for i, rec in enumerate(recommendations[:3], 1):
                    print(f"{i}. {rec['career_name']}")
                    print(f"   Match: {rec['match_percentage']:.1f}%")
                    print(f"   Confidence: {rec['confidence_level']}")
                    print(f"   CF Score: {rec['cf_score']:.3f}")
                    
                    if rec['justifications']:
                        print(f"   Key Reasons:")
                        for justification in rec['justifications'][:2]:
                            print(f"   • {justification}")
                    print()
                
                # Get profile analysis
                analysis_response = requests.post(f"{base_url}/analyze", json=profile_data)
                if analysis_response.status_code == 200:
                    analysis = analysis_response.json()
                    
                    print("🔍 Profile Analysis:")
                    if analysis['strengths']:
                        print("   Strengths:")
                        for strength in analysis['strengths'][:2]:
                            print(f"   • {strength}")
                    
                    if analysis['recommended_skills']:
                        print("   Skills to develop:")
                        for skill in analysis['recommended_skills'][:2]:
                            print(f"   • {skill}")
                    print()
            
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("❌ Error: Could not connect to the API server.")
            print("Make sure the server is running on http://localhost:8000")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")

def test_api_endpoints(base_url: str = "http://localhost:8000"):
    """Test all API endpoints"""
    
    print("\n🔧 Testing API Endpoints")
    print("=" * 30)
    
    endpoints = [
        ("GET", "/", "Health check"),
        ("GET", "/careers", "Get careers"),
        ("GET", "/criteria", "Get criteria"),
        ("GET", "/questions", "Get questions"),
        ("GET", "/market-insights/frontend", "Market insights")
    ]
    
    for method, endpoint, description in endpoints:
        try:
            if method == "GET":
                response = requests.get(f"{base_url}{endpoint}")
            
            if response.status_code == 200:
                print(f"✅ {description}: OK")
            else:
                print(f"❌ {description}: {response.status_code}")
                
        except Exception as e:
            print(f"❌ {description}: Error - {str(e)}")

def main():
    """Main function to run all tests"""
    
    print("🎯 Career Recommendation System - Demo & Testing")
    print("=" * 60)
    
    # Test API endpoints
    test_api_endpoints()
    
    # Test recommendations with sample profiles
    test_recommendations()
    
    print("\n" + "=" * 60)
    print("Demo completed! 🎉")
    print("\nTo start the server manually:")
    print("1. cd backend")
    print("2. pip install -r requirements.txt")
    print("3. python main.py")
    print("\nAPI Documentation: http://localhost:8000/docs")

if __name__ == "__main__":
    main()