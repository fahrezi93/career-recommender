"""
Knowledge Base for Career Recommendation System
=============================================

Berisi semua pengetahuan domain tentang:
- Career paths dan kriteria
- Rules dengan certainty factors
- Market insights
- Forward chaining rules
"""

from typing import Dict, List, Optional
from models import (
    Criteria, CareerPath, Question, Rule, MarketInsight, 
    CategoryType, CriteriaType, DemandLevel
)

class KnowledgeBase:
    """
    Knowledge Base yang berisi semua pengetahuan domain
    untuk sistem rekomendasi karir
    """
    
    def __init__(self):
        self.criteria = self._initialize_criteria()
        self.career_paths = self._initialize_career_paths()
        self.questions = self._initialize_questions()
        self.rules = self._initialize_rules()
        self.market_insights = self._initialize_market_insights()
    
    def _initialize_criteria(self) -> List[Criteria]:
        """Initialize kriteria evaluasi"""
        return [
            # Kriteria Akademis
            Criteria(id="c_algoritma", name="Algoritma & Pemrograman", category=CategoryType.ACADEMIC, type=CriteriaType.BENEFIT, weight=1.2),
            Criteria(id="c_basis_data", name="Basis Data", category=CategoryType.ACADEMIC, type=CriteriaType.BENEFIT, weight=1.1),
            Criteria(id="c_jaringan", name="Jaringan Komputer", category=CategoryType.ACADEMIC, type=CriteriaType.BENEFIT, weight=1.0),
            Criteria(id="c_matematika", name="Matematika & Statistik", category=CategoryType.ACADEMIC, type=CriteriaType.BENEFIT, weight=1.3),
            Criteria(id="c_sistem_informasi", name="Sistem Informasi", category=CategoryType.ACADEMIC, type=CriteriaType.BENEFIT, weight=1.0),
            
            # Kriteria Soft Skills
            Criteria(id="c_kreativitas", name="Kreativitas & Desain", category=CategoryType.SOFT_SKILL, type=CriteriaType.BENEFIT, weight=1.2),
            Criteria(id="c_komunikasi", name="Komunikasi & Kolaborasi", category=CategoryType.SOFT_SKILL, type=CriteriaType.BENEFIT, weight=1.1),
            Criteria(id="c_analitis", name="Pemikiran Analitis", category=CategoryType.SOFT_SKILL, type=CriteriaType.BENEFIT, weight=1.3),
            Criteria(id="c_problem_solving", name="Problem Solving", category=CategoryType.SOFT_SKILL, type=CriteriaType.BENEFIT, weight=1.4),
            Criteria(id="c_detail_oriented", name="Perhatian pada Detail", category=CategoryType.SOFT_SKILL, type=CriteriaType.BENEFIT, weight=1.0),
            Criteria(id="c_leadership", name="Leadership", category=CategoryType.SOFT_SKILL, type=CriteriaType.BENEFIT, weight=1.1),
            
            # Kriteria Teknis
            Criteria(id="c_pemrograman_web", name="Pemrograman Web", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.2),
            Criteria(id="c_desain_ui", name="Desain UI/UX", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.1),
            Criteria(id="c_backend_dev", name="Backend Development", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.2),
            Criteria(id="c_data_analysis", name="Analisis Data", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.3),
            Criteria(id="c_mobile_dev", name="Mobile Development", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.1),
            Criteria(id="c_devops", name="DevOps & Infrastructure", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.2),
            Criteria(id="c_ai_ml", name="AI & Machine Learning", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.4),
            Criteria(id="c_cyber_security", name="Cyber Security", category=CategoryType.TECHNICAL, type=CriteriaType.BENEFIT, weight=1.3),
        ]
    
    def _initialize_career_paths(self) -> List[CareerPath]:
        """Initialize career paths dengan decision matrix yang lebih lengkap"""
        return [
            CareerPath(
                id="frontend",
                name="Frontend Developer",
                description="Membangun antarmuka pengguna yang interaktif dan responsif",
                decision_matrix={
                    "c_algoritma": 4.0, "c_basis_data": 2.5, "c_jaringan": 2.0, "c_matematika": 3.0, "c_sistem_informasi": 3.0,
                    "c_kreativitas": 4.8, "c_komunikasi": 4.0, "c_analitis": 3.5, "c_problem_solving": 4.0, "c_detail_oriented": 4.2,
                    "c_leadership": 3.0, "c_pemrograman_web": 4.9, "c_desain_ui": 4.8, "c_backend_dev": 2.0, 
                    "c_data_analysis": 2.0, "c_mobile_dev": 3.5, "c_devops": 2.5, "c_ai_ml": 2.0, "c_cyber_security": 1.5
                },
                required_skills=["HTML", "CSS", "JavaScript", "React/Vue", "TypeScript"],
                growth_potential="high"
            ),
            CareerPath(
                id="backend",
                name="Backend Developer",
                description="Mengelola server, database, dan logika aplikasi",
                decision_matrix={
                    "c_algoritma": 4.8, "c_basis_data": 4.9, "c_jaringan": 4.2, "c_matematika": 4.0, "c_sistem_informasi": 4.5,
                    "c_kreativitas": 2.0, "c_komunikasi": 3.5, "c_analitis": 4.7, "c_problem_solving": 4.8, "c_detail_oriented": 4.5,
                    "c_leadership": 3.5, "c_pemrograman_web": 3.0, "c_desain_ui": 1.5, "c_backend_dev": 4.9, 
                    "c_data_analysis": 3.5, "c_mobile_dev": 2.0, "c_devops": 4.2, "c_ai_ml": 3.0, "c_cyber_security": 4.0
                },
                required_skills=["Python/Java/Node.js", "SQL", "API Design", "Microservices", "Cloud"],
                growth_potential="high"
            ),
            CareerPath(
                id="fullstack",
                name="Full-Stack Developer",
                description="Menguasai frontend dan backend development",
                decision_matrix={
                    "c_algoritma": 4.5, "c_basis_data": 4.2, "c_jaringan": 3.5, "c_matematika": 3.5, "c_sistem_informasi": 4.2,
                    "c_kreativitas": 3.8, "c_komunikasi": 4.2, "c_analitis": 4.3, "c_problem_solving": 4.7, "c_detail_oriented": 4.0,
                    "c_leadership": 4.0, "c_pemrograman_web": 4.8, "c_desain_ui": 3.5, "c_backend_dev": 4.5, 
                    "c_data_analysis": 3.0, "c_mobile_dev": 3.2, "c_devops": 3.8, "c_ai_ml": 2.5, "c_cyber_security": 2.8
                },
                required_skills=["Frontend Framework", "Backend Language", "Database", "DevOps", "System Design"],
                growth_potential="very_high"
            ),
            CareerPath(
                id="ui_ux",
                name="UI/UX Designer",
                description="Mendesain pengalaman dan antarmuka pengguna",
                decision_matrix={
                    "c_algoritma": 2.0, "c_basis_data": 1.5, "c_jaringan": 1.0, "c_matematika": 2.5, "c_sistem_informasi": 3.0,
                    "c_kreativitas": 4.9, "c_komunikasi": 4.8, "c_analitis": 4.5, "c_problem_solving": 4.2, "c_detail_oriented": 4.7,
                    "c_leadership": 3.8, "c_pemrograman_web": 2.5, "c_desain_ui": 4.9, "c_backend_dev": 1.0, 
                    "c_data_analysis": 3.5, "c_mobile_dev": 2.5, "c_devops": 1.0, "c_ai_ml": 1.5, "c_cyber_security": 1.0
                },
                required_skills=["Figma", "Design Thinking", "Prototyping", "User Research", "Visual Design"],
                growth_potential="high"
            ),
            CareerPath(
                id="data_analyst",
                name="Data Analyst",
                description="Menganalisis data untuk insight bisnis",
                decision_matrix={
                    "c_algoritma": 4.2, "c_basis_data": 4.8, "c_jaringan": 2.5, "c_matematika": 4.9, "c_sistem_informasi": 4.0,
                    "c_kreativitas": 3.2, "c_komunikasi": 4.3, "c_analitis": 4.9, "c_problem_solving": 4.6, "c_detail_oriented": 4.8,
                    "c_leadership": 3.0, "c_pemrograman_web": 2.0, "c_desain_ui": 2.5, "c_backend_dev": 2.5, 
                    "c_data_analysis": 4.9, "c_mobile_dev": 1.0, "c_devops": 2.0, "c_ai_ml": 4.0, "c_cyber_security": 2.0
                },
                required_skills=["SQL", "Python/R", "Statistics", "Tableau/PowerBI", "Excel"],
                growth_potential="very_high"
            ),
            CareerPath(
                id="data_scientist",
                name="Data Scientist",
                description="Menggunakan machine learning untuk prediksi dan insights",
                decision_matrix={
                    "c_algoritma": 4.8, "c_basis_data": 4.7, "c_jaringan": 3.0, "c_matematika": 4.9, "c_sistem_informasi": 4.2,
                    "c_kreativitas": 4.0, "c_komunikasi": 4.0, "c_analitis": 4.9, "c_problem_solving": 4.8, "c_detail_oriented": 4.5,
                    "c_leadership": 3.5, "c_pemrograman_web": 2.5, "c_desain_ui": 2.0, "c_backend_dev": 3.5, 
                    "c_data_analysis": 4.9, "c_mobile_dev": 1.5, "c_devops": 3.0, "c_ai_ml": 4.9, "c_cyber_security": 2.5
                },
                required_skills=["Python", "Machine Learning", "Statistics", "Deep Learning", "Big Data"],
                growth_potential="very_high"
            ),
            CareerPath(
                id="devops",
                name="DevOps Engineer",
                description="Mengotomatisasi deployment dan infrastructure",
                decision_matrix={
                    "c_algoritma": 4.0, "c_basis_data": 3.5, "c_jaringan": 4.8, "c_matematika": 3.0, "c_sistem_informasi": 4.3,
                    "c_kreativitas": 2.5, "c_komunikasi": 4.2, "c_analitis": 4.2, "c_problem_solving": 4.8, "c_detail_oriented": 4.7,
                    "c_leadership": 4.0, "c_pemrograman_web": 3.0, "c_desain_ui": 1.0, "c_backend_dev": 4.0, 
                    "c_data_analysis": 2.5, "c_mobile_dev": 2.0, "c_devops": 4.9, "c_ai_ml": 2.0, "c_cyber_security": 4.5
                },
                required_skills=["Docker", "Kubernetes", "CI/CD", "Cloud Platforms", "Infrastructure as Code"],
                growth_potential="very_high"
            ),
            CareerPath(
                id="mobile",
                name="Mobile Developer",
                description="Mengembangkan aplikasi mobile native dan cross-platform",
                decision_matrix={
                    "c_algoritma": 4.2, "c_basis_data": 3.2, "c_jaringan": 3.0, "c_matematika": 3.0, "c_sistem_informasi": 3.5,
                    "c_kreativitas": 4.0, "c_komunikasi": 3.5, "c_analitis": 3.8, "c_problem_solving": 4.3, "c_detail_oriented": 4.2,
                    "c_leadership": 3.0, "c_pemrograman_web": 2.5, "c_desain_ui": 4.0, "c_backend_dev": 3.0, 
                    "c_data_analysis": 2.0, "c_mobile_dev": 4.9, "c_devops": 2.5, "c_ai_ml": 2.5, "c_cyber_security": 3.0
                },
                required_skills=["React Native/Flutter", "Swift/Kotlin", "Mobile UI", "App Store", "Mobile Architecture"],
                growth_potential="high"
            ),
            CareerPath(
                id="cyber_security",
                name="Cyber Security Specialist",
                description="Melindungi sistem dan data dari ancaman keamanan",
                decision_matrix={
                    "c_algoritma": 4.2, "c_basis_data": 3.8, "c_jaringan": 4.9, "c_matematika": 4.0, "c_sistem_informasi": 4.5,
                    "c_kreativitas": 3.5, "c_komunikasi": 4.0, "c_analitis": 4.8, "c_problem_solving": 4.7, "c_detail_oriented": 4.9,
                    "c_leadership": 3.8, "c_pemrograman_web": 3.0, "c_desain_ui": 1.0, "c_backend_dev": 3.8, 
                    "c_data_analysis": 3.5, "c_mobile_dev": 2.0, "c_devops": 4.0, "c_ai_ml": 3.0, "c_cyber_security": 4.9
                },
                required_skills=["Network Security", "Penetration Testing", "Compliance", "Risk Assessment", "Incident Response"],
                growth_potential="very_high"
            ),
        ]
    
    def _initialize_questions(self) -> List[Question]:
        """Initialize assessment questions"""
        return [
            # Academic questions
            Question(id="q_algoritma", text="Algoritma & Pemrograman", category="academic", criteria_id="c_algoritma"),
            Question(id="q_basis_data", text="Basis Data", category="academic", criteria_id="c_basis_data"),
            Question(id="q_jaringan", text="Jaringan Komputer", category="academic", criteria_id="c_jaringan"),
            Question(id="q_matematika", text="Matematika & Statistik", category="academic", criteria_id="c_matematika"),
            Question(id="q_sistem_informasi", text="Sistem Informasi", category="academic", criteria_id="c_sistem_informasi"),
            
            # Interest questions
            Question(id="q_kreativitas", text="Seberapa tertarik Anda dengan pekerjaan kreatif dan desain?", category="interest", criteria_id="c_kreativitas"),
            Question(id="q_komunikasi", text="Seberapa nyaman Anda berkomunikasi dan berkolaborasi?", category="interest", criteria_id="c_komunikasi"),
            Question(id="q_analitis", text="Seberapa suka Anda menganalisis masalah kompleks?", category="interest", criteria_id="c_analitis"),
            Question(id="q_problem_solving", text="Seberapa tertarik Anda memecahkan masalah teknis?", category="interest", criteria_id="c_problem_solving"),
            Question(id="q_detail", text="Seberapa teliti Anda terhadap detail?", category="interest", criteria_id="c_detail_oriented"),
            Question(id="q_leadership", text="Seberapa tertarik Anda memimpin tim?", category="interest", criteria_id="c_leadership"),
            
            # Skill questions
            Question(id="q_web_programming", text="Pemrograman Web (HTML, CSS, JavaScript)", category="skill", criteria_id="c_pemrograman_web"),
            Question(id="q_ui_design", text="UI/UX Design (Figma, Prototyping)", category="skill", criteria_id="c_desain_ui"),
            Question(id="q_backend", text="Backend Development (API, Database)", category="skill", criteria_id="c_backend_dev"),
            Question(id="q_data_analysis", text="Data Analysis (SQL, Python, Visualization)", category="skill", criteria_id="c_data_analysis"),
            Question(id="q_mobile", text="Mobile Development (Android, iOS)", category="skill", criteria_id="c_mobile_dev"),
            Question(id="q_devops", text="DevOps (Docker, Cloud, CI/CD)", category="skill", criteria_id="c_devops"),
            Question(id="q_ai_ml", text="AI & Machine Learning", category="skill", criteria_id="c_ai_ml"),
            Question(id="q_security", text="Cyber Security", category="skill", criteria_id="c_cyber_security"),
        ]
    
    def _initialize_rules(self) -> List[Rule]:
        """Initialize forward chaining rules dengan certainty factors"""
        rules = []
        
        # Frontend Developer Rules
        rules.extend([
            Rule(id="r_frontend_1", antecedent={"c_pemrograman_web": 4.0, "c_desain_ui": 4.0}, 
                 consequent="frontend", cf_expert=0.9, 
                 description="Jika mahir web programming dan UI design, maka cocok jadi frontend developer", priority=1),
            Rule(id="r_frontend_2", antecedent={"c_kreativitas": 4.0, "c_detail_oriented": 3.5}, 
                 consequent="frontend", cf_expert=0.8, 
                 description="Jika kreatif dan detail-oriented, maka cocok jadi frontend developer", priority=2),
            Rule(id="r_frontend_3", antecedent={"c_pemrograman_web": 3.5, "c_komunikasi": 3.5}, 
                 consequent="frontend", cf_expert=0.7, 
                 description="Jika lumayan di web programming dan komunikasi baik, maka bisa jadi frontend developer", priority=3),
        ])
        
        # Backend Developer Rules
        rules.extend([
            Rule(id="r_backend_1", antecedent={"c_algoritma": 4.0, "c_basis_data": 4.0, "c_backend_dev": 4.0}, 
                 consequent="backend", cf_expert=0.95, 
                 description="Jika kuat algoritma, database, dan backend dev, maka sangat cocok jadi backend developer", priority=1),
            Rule(id="r_backend_2", antecedent={"c_problem_solving": 4.0, "c_analitis": 4.0}, 
                 consequent="backend", cf_expert=0.85, 
                 description="Jika problem solving dan analytical thinking kuat, maka cocok jadi backend developer", priority=2),
            Rule(id="r_backend_3", antecedent={"c_sistem_informasi": 3.5, "c_jaringan": 3.5}, 
                 consequent="backend", cf_expert=0.75, 
                 description="Jika paham sistem informasi dan jaringan, maka bisa jadi backend developer", priority=3),
        ])
        
        # Data Scientist Rules
        rules.extend([
            Rule(id="r_ds_1", antecedent={"c_matematika": 4.0, "c_ai_ml": 4.0, "c_data_analysis": 4.0}, 
                 consequent="data_scientist", cf_expert=0.95, 
                 description="Jika kuat matematika, AI/ML, dan data analysis, maka sangat cocok jadi data scientist", priority=1),
            Rule(id="r_ds_2", antecedent={"c_analitis": 4.0, "c_algoritma": 4.0}, 
                 consequent="data_scientist", cf_expert=0.85, 
                 description="Jika analytical thinking dan algoritma kuat, maka cocok jadi data scientist", priority=2),
            Rule(id="r_ds_3", antecedent={"c_matematika": 3.5, "c_problem_solving": 4.0}, 
                 consequent="data_scientist", cf_expert=0.75, 
                 description="Jika matematika lumayan dan problem solving kuat, maka bisa jadi data scientist", priority=3),
        ])
        
        # UI/UX Designer Rules
        rules.extend([
            Rule(id="r_ux_1", antecedent={"c_kreativitas": 4.0, "c_desain_ui": 4.0, "c_komunikasi": 4.0}, 
                 consequent="ui_ux", cf_expert=0.9, 
                 description="Jika kreatif, mahir UI design, dan komunikatif, maka sangat cocok jadi UI/UX designer", priority=1),
            Rule(id="r_ux_2", antecedent={"c_analitis": 4.0, "c_detail_oriented": 4.0}, 
                 consequent="ui_ux", cf_expert=0.8, 
                 description="Jika analytical dan detail-oriented, maka cocok jadi UI/UX designer", priority=2),
        ])
        
        # DevOps Rules
        rules.extend([
            Rule(id="r_devops_1", antecedent={"c_devops": 4.0, "c_jaringan": 4.0, "c_problem_solving": 4.0}, 
                 consequent="devops", cf_expert=0.9, 
                 description="Jika mahir DevOps tools, jaringan, dan problem solving, maka sangat cocok jadi DevOps engineer", priority=1),
            Rule(id="r_devops_2", antecedent={"c_sistem_informasi": 4.0, "c_detail_oriented": 4.0}, 
                 consequent="devops", cf_expert=0.8, 
                 description="Jika paham sistem informasi dan detail-oriented, maka cocok jadi DevOps engineer", priority=2),
        ])
        
        # Full-stack Rules
        rules.extend([
            Rule(id="r_fullstack_1", antecedent={"c_pemrograman_web": 4.0, "c_backend_dev": 4.0, "c_problem_solving": 4.0}, 
                 consequent="fullstack", cf_expert=0.9, 
                 description="Jika mahir web programming, backend dev, dan problem solving, maka sangat cocok jadi full-stack developer", priority=1),
            Rule(id="r_fullstack_2", antecedent={"c_komunikasi": 3.5, "c_leadership": 3.5}, 
                 consequent="fullstack", cf_expert=0.75, 
                 description="Jika komunikatif dan punya leadership, maka bisa jadi full-stack developer", priority=2),
        ])
        
        # Mobile Developer Rules
        rules.extend([
            Rule(id="r_mobile_1", antecedent={"c_mobile_dev": 4.0, "c_desain_ui": 3.5}, 
                 consequent="mobile", cf_expert=0.9, 
                 description="Jika mahir mobile development dan UI design, maka sangat cocok jadi mobile developer", priority=1),
            Rule(id="r_mobile_2", antecedent={"c_algoritma": 4.0, "c_problem_solving": 3.5}, 
                 consequent="mobile", cf_expert=0.8, 
                 description="Jika kuat algoritma dan problem solving, maka cocok jadi mobile developer", priority=2),
        ])
        
        # Cyber Security Rules
        rules.extend([
            Rule(id="r_security_1", antecedent={"c_cyber_security": 4.0, "c_jaringan": 4.0, "c_detail_oriented": 4.0}, 
                 consequent="cyber_security", cf_expert=0.95, 
                 description="Jika mahir security, jaringan, dan detail-oriented, maka sangat cocok jadi cyber security specialist", priority=1),
            Rule(id="r_security_2", antecedent={"c_analitis": 4.0, "c_problem_solving": 4.0}, 
                 consequent="cyber_security", cf_expert=0.85, 
                 description="Jika analytical dan problem solving kuat, maka cocok jadi cyber security specialist", priority=2),
        ])
        
        return rules
    
    def _initialize_market_insights(self) -> List[MarketInsight]:
        """Initialize market insights"""
        return [
            MarketInsight(
                career_id="frontend",
                trending_skills=["React", "TypeScript", "Next.js", "Tailwind CSS", "Vue 3", "Svelte"],
                demand_level=DemandLevel.HIGH,
                average_salary="Rp 8-15 juta/bulan",
                job_growth="25% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="backend",
                trending_skills=["Node.js", "Python", "Go", "Microservices", "GraphQL", "Docker"],
                demand_level=DemandLevel.HIGH,
                average_salary="Rp 9-18 juta/bulan",
                job_growth="30% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="fullstack",
                trending_skills=["MERN Stack", "T3 Stack", "Serverless", "Docker", "AWS", "Next.js"],
                demand_level=DemandLevel.HIGH,
                average_salary="Rp 10-20 juta/bulan",
                job_growth="35% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="ui_ux",
                trending_skills=["Figma", "Design Systems", "Prototyping", "User Research", "Accessibility", "Design Thinking"],
                demand_level=DemandLevel.MEDIUM,
                average_salary="Rp 7-14 juta/bulan",
                job_growth="20% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="data_analyst",
                trending_skills=["Python", "SQL", "Tableau", "Power BI", "Excel", "Statistics"],
                demand_level=DemandLevel.HIGH,
                average_salary="Rp 8-16 juta/bulan",
                job_growth="28% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="data_scientist",
                trending_skills=["Python", "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "Big Data"],
                demand_level=DemandLevel.VERY_HIGH,
                average_salary="Rp 12-25 juta/bulan",
                job_growth="40% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="devops",
                trending_skills=["Kubernetes", "Terraform", "CI/CD", "AWS/Azure", "Monitoring", "Docker"],
                demand_level=DemandLevel.HIGH,
                average_salary="Rp 12-25 juta/bulan",
                job_growth="32% per tahun",
                remote_friendly=True
            ),
            MarketInsight(
                career_id="mobile",
                trending_skills=["React Native", "Flutter", "Swift", "Kotlin", "Cross-platform", "Native"],
                demand_level=DemandLevel.MEDIUM,
                average_salary="Rp 8-16 juta/bulan",
                job_growth="22% per tahun",
                remote_friendly=False
            ),
            MarketInsight(
                career_id="cyber_security",
                trending_skills=["Penetration Testing", "SIEM", "Cloud Security", "Compliance", "Risk Assessment", "Incident Response"],
                demand_level=DemandLevel.VERY_HIGH,
                average_salary="Rp 15-30 juta/bulan",
                job_growth="45% per tahun",
                remote_friendly=False
            ),
        ]
    
    # Getter methods
    def get_all_careers(self) -> List[CareerPath]:
        return self.career_paths
    
    def get_all_criteria(self) -> List[Criteria]:
        return self.criteria
    
    def get_all_questions(self) -> List[Question]:
        return self.questions
    
    def get_all_rules(self) -> List[Rule]:
        return self.rules
    
    def get_career_by_id(self, career_id: str) -> Optional[CareerPath]:
        return next((career for career in self.career_paths if career.id == career_id), None)
    
    def get_criteria_by_id(self, criteria_id: str) -> Optional[Criteria]:
        return next((criteria for criteria in self.criteria if criteria.id == criteria_id), None)
    
    def get_rules_for_career(self, career_id: str) -> List[Rule]:
        return [rule for rule in self.rules if rule.consequent == career_id]
    
    def get_market_insights(self, career_id: str) -> Optional[MarketInsight]:
        return next((insight for insight in self.market_insights if insight.career_id == career_id), None)