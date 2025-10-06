"""
Test suite for the Career Recommendation System
"""

import pytest
from fastapi.testclient import TestClient
from main import app
from knowledge_base import KnowledgeBase
from inference_engine import CareerInferenceEngine, CertaintyFactorCalculator
from models import UserInput, Fact

client = TestClient(app)

class TestAPI:
    """Test API endpoints"""
    
    def test_root_endpoint(self):
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
    
    def test_get_careers(self):
        response = client.get("/careers")
        assert response.status_code == 200
        data = response.json()
        assert "careers" in data
        assert len(data["careers"]) > 0
        
        # Check structure of first career
        career = data["careers"][0]
        assert "id" in career
        assert "name" in career
        assert "description" in career
    
    def test_get_criteria(self):
        response = client.get("/criteria")
        assert response.status_code == 200
        data = response.json()
        assert "criteria" in data
        assert len(data["criteria"]) > 0
    
    def test_get_questions(self):
        response = client.get("/questions")
        assert response.status_code == 200
        data = response.json()
        assert "questions" in data
        assert len(data["questions"]) > 0
    
    def test_career_recommendations(self):
        # Sample user input
        user_input = {
            "academic_scores": {
                "algoritma": 85,
                "basis_data": 78,
                "matematika": 82
            },
            "academic_confidence": {
                "algoritma": 0.8,
                "basis_data": 0.7,
                "matematika": 0.9
            },
            "skill_ratings": {
                "c_pemrograman_web": 4,
                "c_backend_dev": 3,
                "c_data_analysis": 4
            },
            "skill_confidence": {
                "c_pemrograman_web": 0.9,
                "c_backend_dev": 0.6,
                "c_data_analysis": 0.8
            },
            "interest_ratings": {
                "c_problem_solving": 5,
                "c_analitis": 4,
                "c_detail_oriented": 4
            },
            "interest_confidence": {
                "c_problem_solving": 0.9,
                "c_analitis": 0.8,
                "c_detail_oriented": 0.7
            }
        }
        
        response = client.post("/recommend", json=user_input)
        assert response.status_code == 200
        
        recommendations = response.json()
        assert len(recommendations) > 0
        
        # Check structure of recommendation
        rec = recommendations[0]
        assert "career_id" in rec
        assert "career_name" in rec
        assert "cf_score" in rec
        assert "match_percentage" in rec
        assert "justifications" in rec
        
        # Recommendations should be sorted by cf_score
        for i in range(1, len(recommendations)):
            assert recommendations[i-1]["cf_score"] >= recommendations[i]["cf_score"]
    
    def test_analyze_profile(self):
        user_input = {
            "academic_scores": {"algoritma": 90, "matematika": 85},
            "academic_confidence": {"algoritma": 0.9, "matematika": 0.8},
            "skill_ratings": {"c_pemrograman_web": 4, "c_ai_ml": 3},
            "skill_confidence": {"c_pemrograman_web": 0.8, "c_ai_ml": 0.7},
            "interest_ratings": {"c_problem_solving": 5, "c_kreativitas": 3},
            "interest_confidence": {"c_problem_solving": 0.9, "c_kreativitas": 0.6}
        }
        
        response = client.post("/analyze", json=user_input)
        assert response.status_code == 200
        
        analysis = response.json()
        assert "strengths" in analysis
        assert "weaknesses" in analysis
        assert "recommended_skills" in analysis
        assert "personality_traits" in analysis
        assert "learning_path" in analysis
    
    def test_market_insights(self):
        response = client.get("/market-insights/frontend")
        assert response.status_code == 200
        
        insights = response.json()
        assert "career_id" in insights
        assert "trending_skills" in insights
        assert "demand_level" in insights
        assert "average_salary" in insights
    
    def test_market_insights_not_found(self):
        response = client.get("/market-insights/nonexistent")
        assert response.status_code == 404

class TestKnowledgeBase:
    """Test Knowledge Base functionality"""
    
    def setup_method(self):
        self.kb = KnowledgeBase()
    
    def test_initialization(self):
        assert len(self.kb.criteria) > 0
        assert len(self.kb.career_paths) > 0
        assert len(self.kb.rules) > 0
        assert len(self.kb.market_insights) > 0
    
    def test_get_career_by_id(self):
        career = self.kb.get_career_by_id("frontend")
        assert career is not None
        assert career.id == "frontend"
        assert career.name == "Frontend Developer"
        
        # Test non-existent career
        career = self.kb.get_career_by_id("nonexistent")
        assert career is None
    
    def test_get_criteria_by_id(self):
        criteria = self.kb.get_criteria_by_id("c_algoritma")
        assert criteria is not None
        assert criteria.id == "c_algoritma"
        
        # Test non-existent criteria
        criteria = self.kb.get_criteria_by_id("nonexistent")
        assert criteria is None
    
    def test_get_rules_for_career(self):
        rules = self.kb.get_rules_for_career("frontend")
        assert len(rules) > 0
        
        for rule in rules:
            assert rule.consequent == "frontend"
    
    def test_get_market_insights(self):
        insights = self.kb.get_market_insights("data_scientist")
        assert insights is not None
        assert insights.career_id == "data_scientist"
        assert len(insights.trending_skills) > 0

class TestCertaintyFactorCalculator:
    """Test Certainty Factor calculations"""
    
    def setup_method(self):
        self.cf_calc = CertaintyFactorCalculator()
    
    def test_combine_cf_positive(self):
        # Test combining positive CFs
        result = self.cf_calc.combine_cf(0.6, 0.4)
        expected = 0.6 + 0.4 * (1 - 0.6)  # 0.6 + 0.16 = 0.76
        assert abs(result - expected) < 0.001
    
    def test_combine_cf_negative(self):
        # Test combining negative CFs
        result = self.cf_calc.combine_cf(-0.6, -0.4)
        expected = -0.6 + (-0.4) * (1 + (-0.6))  # -0.6 + (-0.4) * 0.4 = -0.76
        assert abs(result - expected) < 0.001
    
    def test_combine_cf_mixed(self):
        # Test combining mixed CFs
        result = self.cf_calc.combine_cf(0.6, -0.4)
        expected = (0.6 + (-0.4)) / (1 - min(0.6, 0.4))  # 0.2 / 0.6 = 0.333...
        assert abs(result - expected) < 0.001

class TestInferenceEngine:
    """Test Inference Engine functionality"""
    
    def setup_method(self):
        self.kb = KnowledgeBase()
        self.engine = CareerInferenceEngine(self.kb)
    
    def test_convert_user_input_to_facts(self):
        user_input = UserInput(
            academic_scores={"algoritma": 85},
            academic_confidence={"algoritma": 0.8},
            skill_ratings={"c_pemrograman_web": 4},
            skill_confidence={"c_pemrograman_web": 0.9},
            interest_ratings={"c_kreativitas": 3},
            interest_confidence={"c_kreativitas": 0.7}
        )
        
        facts = self.engine._convert_user_input_to_facts(user_input)
        assert len(facts) == 3
        
        # Check academic fact
        academic_fact = next(f for f in facts if f.criteria_id == "c_algoritma")
        assert academic_fact.value == 4.25  # 85/100 * 5 = 4.25
        assert academic_fact.confidence == 0.8
    
    def test_generate_next_steps(self):
        next_steps = self.engine._generate_next_steps("frontend", 0.8)
        assert len(next_steps) > 0
        assert any("skill" in step.lower() for step in next_steps)
    
    def test_infer_career_recommendations(self):
        user_input = UserInput(
            academic_scores={"algoritma": 90, "basis_data": 85},
            academic_confidence={"algoritma": 0.9, "basis_data": 0.8},
            skill_ratings={"c_pemrograman_web": 4, "c_backend_dev": 4},
            skill_confidence={"c_pemrograman_web": 0.9, "c_backend_dev": 0.8},
            interest_ratings={"c_problem_solving": 5, "c_analitis": 4},
            interest_confidence={"c_problem_solving": 0.9, "c_analitis": 0.8}
        )
        
        recommendations = self.engine.infer_career_recommendations(user_input)
        assert len(recommendations) > 0
        assert len(recommendations) <= 5  # Should return max 5 recommendations
        
        # Check that recommendations are sorted by cf_score
        for i in range(1, len(recommendations)):
            assert recommendations[i-1].cf_score >= recommendations[i].cf_score
        
        # Check recommendation structure
        rec = recommendations[0]
        assert rec.career_id is not None
        assert rec.career_name is not None
        assert 0 <= rec.cf_score <= 1
        assert 0 <= rec.match_percentage <= 100
        assert len(rec.justifications) > 0
    
    def test_analyze_user_profile(self):
        user_input = UserInput(
            academic_scores={"algoritma": 95, "matematika": 90},
            academic_confidence={"algoritma": 0.9, "matematika": 0.8},
            skill_ratings={"c_pemrograman_web": 5, "c_ai_ml": 2},
            skill_confidence={"c_pemrograman_web": 0.9, "c_ai_ml": 0.5},
            interest_ratings={"c_problem_solving": 5, "c_kreativitas": 2},
            interest_confidence={"c_problem_solving": 0.9, "c_kreativitas": 0.4}
        )
        
        analysis = self.engine.analyze_user_profile(user_input)
        
        assert len(analysis.strengths) > 0
        assert len(analysis.learning_path) > 0
        
        # Should identify strong areas
        strengths_text = " ".join(analysis.strengths).lower()
        assert "algoritma" in strengths_text or "programming" in strengths_text

if __name__ == "__main__":
    pytest.main([__file__, "-v"])