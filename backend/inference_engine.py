"""
Forward Chaining Inference Engine
================================

Implements a forward chaining inference engine with certainty factor
for career recommendation system.

Features:
- Forward chaining rule evaluation
- Certainty factor calculations
- Fact assertion and retraction
- Conflict resolution
- Explanation generation
"""

import math
from typing import Dict, List, Tuple, Optional
from models import (
    UserInput, Fact, Rule, CareerRecommendation, 
    InferenceResult, UserProfileAnalysis
)
from knowledge_base import KnowledgeBase

class CertaintyFactorCalculator:
    """Handles certainty factor calculations"""
    
    @staticmethod
    def combine_cf(cf1: float, cf2: float) -> float:
        """
        Combine two certainty factors using the standard CF combination formula:
        CF(A,B) = CF(A) + CF(B) * (1 - CF(A)) if both positive
        """
        if cf1 >= 0 and cf2 >= 0:
            return cf1 + cf2 * (1 - cf1)
        elif cf1 < 0 and cf2 < 0:
            return cf1 + cf2 * (1 + cf1)
        else:
            return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))
    
    @staticmethod
    def calculate_rule_cf(rule: Rule, facts: List[Fact]) -> float:
        """
        Calculate the certainty factor for a rule given current facts
        CF_rule = CF_expert * min(CF_antecedent_conditions)
        """
        if not rule.antecedent:
            return 0.0
        
        min_cf = 1.0
        satisfied_conditions = 0
        
        for criteria_id, threshold in rule.antecedent.items():
            # Find the fact for this criteria
            fact = next((f for f in facts if f.criteria_id == criteria_id), None)
            if fact and fact.value >= threshold:
                # Scale the fact confidence based on how much it exceeds threshold
                threshold_ratio = min(fact.value / threshold, 2.0)  # Cap at 2x
                scaled_cf = fact.confidence * threshold_ratio * 0.5  # Scale down
                min_cf = min(min_cf, scaled_cf)
                satisfied_conditions += 1
        
        # All antecedent conditions must be satisfied
        if satisfied_conditions == len(rule.antecedent):
            return rule.cf_expert * min_cf
        else:
            return 0.0

class ForwardChainingEngine:
    """Forward chaining inference engine"""
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.cf_calculator = CertaintyFactorCalculator()
        self.facts: List[Fact] = []
        self.fired_rules: List[str] = []
        self.inference_trace: List[str] = []
    
    def reset(self):
        """Reset the inference engine state"""
        self.facts.clear()
        self.fired_rules.clear()
        self.inference_trace.clear()
    
    def assert_fact(self, fact: Fact):
        """Assert a new fact into working memory"""
        # Remove existing fact for the same criteria if exists
        self.facts = [f for f in self.facts if f.criteria_id != fact.criteria_id]
        self.facts.append(fact)
        self.inference_trace.append(f"Asserted: {fact.criteria_id} = {fact.value} (CF: {fact.confidence})")
    
    def get_facts_for_criteria(self, criteria_id: str) -> Optional[Fact]:
        """Get fact for specific criteria"""
        return next((fact for fact in self.facts if fact.criteria_id == criteria_id), None)
    
    def evaluate_rule(self, rule: Rule) -> Tuple[bool, float]:
        """
        Evaluate if a rule can be fired and calculate its certainty factor
        Returns: (can_fire, certainty_factor)
        """
        if rule.id in self.fired_rules:
            return False, 0.0
        
        cf = self.cf_calculator.calculate_rule_cf(rule, self.facts)
        can_fire = cf > 0.1  # Minimum threshold for rule firing
        
        return can_fire, cf
    
    def fire_rule(self, rule: Rule, cf: float) -> str:
        """Fire a rule and return justification"""
        self.fired_rules.append(rule.id)
        justification = f"{rule.description} (CF: {cf:.2f})"
        self.inference_trace.append(f"Fired rule {rule.id}: {justification}")
        return justification
    
    def forward_chain(self) -> Dict[str, InferenceResult]:
        """
        Execute forward chaining algorithm
        Returns inference results for each career
        """
        results = {}
        
        # Group rules by career
        career_rules = {}
        for rule in self.kb.get_all_rules():
            if rule.consequent not in career_rules:
                career_rules[rule.consequent] = []
            career_rules[rule.consequent].append(rule)
        
        # Process each career
        for career_id, rules in career_rules.items():
            combined_cf = 0.0
            fired_rule_ids = []
            justifications = []
            
            # Sort rules by priority (higher priority first)
            sorted_rules = sorted(rules, key=lambda r: r.priority, reverse=True)
            
            for rule in sorted_rules:
                can_fire, rule_cf = self.evaluate_rule(rule)
                
                if can_fire:
                    justification = self.fire_rule(rule, rule_cf)
                    justifications.append(justification)
                    fired_rule_ids.append(rule.id)
                    
                    # Combine certainty factors
                    if combined_cf == 0.0:
                        combined_cf = rule_cf
                    else:
                        combined_cf = self.cf_calculator.combine_cf(combined_cf, rule_cf)
            
            # Determine confidence level
            if combined_cf >= 0.8:
                confidence_level = "Very High"
            elif combined_cf >= 0.6:
                confidence_level = "High"
            elif combined_cf >= 0.4:
                confidence_level = "Medium"
            elif combined_cf >= 0.2:
                confidence_level = "Low"
            else:
                confidence_level = "Very Low"
            
            results[career_id] = InferenceResult(
                career_id=career_id,
                cf_score=combined_cf,
                fired_rules=fired_rule_ids,
                justifications=justifications[:4],  # Top 4 justifications
                confidence_level=confidence_level
            )
        
        return results

class CareerInferenceEngine:
    """Main inference engine for career recommendations"""
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.fc_engine = ForwardChainingEngine(knowledge_base)
    
    def _convert_user_input_to_facts(self, user_input: UserInput) -> List[Fact]:
        """Convert user input to facts for inference"""
        facts = []
        fact_id = 1
        
        # Academic scores (0-100) -> normalize to 0-5
        for subject, score in user_input.academic_scores.items():
            criteria_id = f"c_{subject}"
            normalized_score = (score / 100) * 5  # Convert to 0-5 scale
            confidence = user_input.academic_confidence.get(subject, 0.7)
            
            facts.append(Fact(
                id=f"fact_{fact_id}",
                criteria_id=criteria_id,
                value=normalized_score,
                confidence=confidence,
                source="academic_input"
            ))
            fact_id += 1
        
        # Skill ratings (1-5)
        for skill, rating in user_input.skill_ratings.items():
            confidence = user_input.skill_confidence.get(skill, 0.7)
            
            facts.append(Fact(
                id=f"fact_{fact_id}",
                criteria_id=skill,
                value=rating,
                confidence=confidence,
                source="skill_input"
            ))
            fact_id += 1
        
        # Interest ratings (1-5)
        for interest, rating in user_input.interest_ratings.items():
            confidence = user_input.interest_confidence.get(interest, 0.7)
            
            facts.append(Fact(
                id=f"fact_{fact_id}",
                criteria_id=interest,
                value=rating,
                confidence=confidence,
                source="interest_input"
            ))
            fact_id += 1
        
        return facts
    
    def _generate_next_steps(self, career_id: str, cf_score: float) -> List[str]:
        """Generate recommended next steps for a career path"""
        career = self.kb.get_career_by_id(career_id)
        if not career:
            return []
        
        next_steps = []
        
        if cf_score >= 0.7:
            next_steps.extend([
                f"Fokus mengembangkan skill utama: {', '.join(career.required_skills[:3])}",
                "Mulai membuat portfolio project",
                "Ikuti course online atau bootcamp"
            ])
        elif cf_score >= 0.4:
            next_steps.extend([
                "Pelajari fundamental skill yang dibutuhkan",
                "Ikuti tutorial dan practice coding",
                "Join komunitas developer terkait"
            ])
        else:
            next_steps.extend([
                "Eksplorasi lebih dalam tentang bidang ini",
                "Coba project kecil untuk menguji minat",
                "Konsultasi dengan professional di bidang ini"
            ])
        
        # Add career-specific recommendations
        if career_id == "frontend":
            next_steps.append("Belajar React atau Vue.js framework")
        elif career_id == "backend":
            next_steps.append("Pelajari database design dan API development")
        elif career_id == "data_scientist":
            next_steps.append("Strengthen mathematical and statistical foundation")
        elif career_id == "ui_ux":
            next_steps.append("Build a strong design portfolio")
        
        return next_steps[:4]  # Return top 4 recommendations
    
    def infer_career_recommendations(self, user_input: UserInput) -> List[CareerRecommendation]:
        """
        Main method to generate career recommendations using forward chaining
        """
        # Reset inference engine
        self.fc_engine.reset()
        
        # Convert user input to facts
        facts = self._convert_user_input_to_facts(user_input)
        
        # Assert facts into working memory
        for fact in facts:
            self.fc_engine.assert_fact(fact)
        
        # Execute forward chaining
        inference_results = self.fc_engine.forward_chain()
        
        # Convert to career recommendations
        recommendations = []
        
        for career_id, result in inference_results.items():
            career = self.kb.get_career_by_id(career_id)
            if not career:
                continue
            
            market_insights = self.kb.get_market_insights(career_id)
            next_steps = self._generate_next_steps(career_id, result.cf_score)
            
            # Calculate match percentage (0-100)
            match_percentage = min(result.cf_score * 100, 100)
            
            recommendation = CareerRecommendation(
                career_id=career_id,
                career_name=career.name,
                description=career.description,
                cf_score=result.cf_score,
                confidence_level=result.confidence_level,
                match_percentage=match_percentage,
                fired_rules=result.fired_rules,
                justifications=result.justifications,
                market_insights=market_insights,
                recommended_next_steps=next_steps
            )
            
            recommendations.append(recommendation)
        
        # Sort by CF score (highest first)
        recommendations.sort(key=lambda x: x.cf_score, reverse=True)
        
        return recommendations[:5]  # Return top 5 recommendations
    
    def analyze_user_profile(self, user_input: UserInput) -> UserProfileAnalysis:
        """
        Analyze user profile and provide detailed insights
        """
        # Convert user input to facts for analysis
        facts = self._convert_user_input_to_facts(user_input)
        
        strengths = []
        weaknesses = []
        recommended_skills = []
        personality_traits = []
        learning_path = []
        
        # Analyze academic strengths/weaknesses
        academic_scores = []
        for fact in facts:
            if fact.source == "academic_input":
                criteria = self.kb.get_criteria_by_id(fact.criteria_id)
                if criteria:
                    academic_scores.append((criteria.name, fact.value))
        
        academic_scores.sort(key=lambda x: x[1], reverse=True)
        
        # Top academic strengths
        if academic_scores:
            top_academic = academic_scores[:2]
            strengths.extend([f"Kuat di {name}" for name, _ in top_academic])
            
            # Bottom academic areas
            bottom_academic = academic_scores[-2:]
            weaknesses.extend([f"Perlu improvement di {name}" for name, _ in bottom_academic if name])
        
        # Analyze skill levels
        skill_scores = []
        for fact in facts:
            if fact.source == "skill_input":
                criteria = self.kb.get_criteria_by_id(fact.criteria_id)
                if criteria:
                    skill_scores.append((criteria.name, fact.value))
        
        skill_scores.sort(key=lambda x: x[1], reverse=True)
        
        if skill_scores:
            # Strong skills
            strong_skills = [name for name, score in skill_scores if score >= 4.0]
            strengths.extend([f"Skill tinggi: {skill}" for skill in strong_skills[:2]])
            
            # Skills to develop
            weak_skills = [name for name, score in skill_scores if score < 3.0]
            recommended_skills.extend(weak_skills[:3])
        
        # Analyze interests and personality traits
        interest_scores = []
        for fact in facts:
            if fact.source == "interest_input":
                criteria = self.kb.get_criteria_by_id(fact.criteria_id)
                if criteria:
                    interest_scores.append((criteria.name, fact.value))
        
        interest_scores.sort(key=lambda x: x[1], reverse=True)
        
        if interest_scores:
            top_interests = interest_scores[:3]
            for name, score in top_interests:
                if score >= 4.0:
                    if "Kreativitas" in name:
                        personality_traits.append("Creative thinker")
                    elif "Problem Solving" in name:
                        personality_traits.append("Problem solver")
                    elif "Analitis" in name:
                        personality_traits.append("Analytical minded")
                    elif "Komunikasi" in name:
                        personality_traits.append("Good communicator")
                    elif "Detail" in name:
                        personality_traits.append("Detail-oriented")
        
        # Generate learning path based on analysis
        if strengths:
            learning_path.append(f"Leverage your strength in {strengths[0].split(': ')[-1]}")
        
        if recommended_skills:
            learning_path.append(f"Focus on developing {recommended_skills[0]}")
            learning_path.append("Take online courses or bootcamps")
        
        learning_path.extend([
            "Build projects to apply your skills",
            "Join relevant communities and networks",
            "Seek mentorship from industry professionals"
        ])
        
        return UserProfileAnalysis(
            strengths=strengths[:4],
            weaknesses=weaknesses[:3],
            recommended_skills=recommended_skills[:4],
            personality_traits=personality_traits[:4],
            learning_path=learning_path[:5]
        )