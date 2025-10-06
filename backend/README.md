# Career Recommendation System - Backend

A Python-based expert system for career recommendation using forward chaining inference engine and certainty factors.

## Features

- **Forward Chaining Inference Engine**: Rule-based reasoning system
- **Certainty Factor Calculations**: Handles uncertainty in expert knowledge  
- **Multiple Career Paths**: Supports 9 different IT career recommendations
- **Comprehensive Knowledge Base**: 18 criteria across academic, soft skills, and technical areas
- **REST API**: FastAPI-based web service
- **Detailed Analysis**: User profile analysis and next steps recommendations

## Supported Career Paths

1. **Frontend Developer** - UI/UX focused web development
2. **Backend Developer** - Server-side and database development  
3. **Full-Stack Developer** - End-to-end web development
4. **UI/UX Designer** - User interface and experience design
5. **Data Analyst** - Data processing and business insights
6. **Data Scientist** - Machine learning and predictive analytics
7. **DevOps Engineer** - Infrastructure and deployment automation
8. **Mobile Developer** - Native and cross-platform mobile apps
9. **Cyber Security Specialist** - Information security and risk management

## System Architecture

### Knowledge Base (`knowledge_base.py`)
- **Criteria**: 18 evaluation criteria with weights and categories
- **Career Paths**: Decision matrices for each career with skill requirements
- **Rules**: Forward chaining rules with expert certainty factors
- **Market Insights**: Current industry trends and salary information

### Inference Engine (`inference_engine.py`)
- **Forward Chaining**: Rule evaluation and fact assertion
- **Certainty Factor Calculator**: CF combination and rule evaluation
- **User Profile Analysis**: Strengths, weaknesses, and learning path generation

### API Layer (`main.py`)
- **REST Endpoints**: FastAPI-based web service
- **Input Validation**: Pydantic models for type safety
- **CORS Support**: Frontend integration ready

## Installation

1. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the server**:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### GET `/`
Health check and API information

### GET `/careers`
Get all available career paths

### GET `/criteria` 
Get all evaluation criteria

### GET `/questions`
Get assessment questions for frontend

### POST `/recommend`
Get career recommendations based on user input
```json
{
  "academic_scores": {"algoritma": 85, "basis_data": 78},
  "academic_confidence": {"algoritma": 0.8, "basis_data": 0.7},
  "skill_ratings": {"c_pemrograman_web": 4, "c_desain_ui": 3},
  "skill_confidence": {"c_pemrograman_web": 0.9, "c_desain_ui": 0.6},
  "interest_ratings": {"c_kreativitas": 4, "c_problem_solving": 5},
  "interest_confidence": {"c_kreativitas": 0.8, "c_problem_solving": 0.9}
}
```

### POST `/analyze`
Get detailed user profile analysis

### GET `/market-insights/{career_id}`
Get market insights for specific career

## Example Usage

```python
import requests

# Example user input
user_data = {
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

# Get recommendations
response = requests.post("http://localhost:8000/recommend", json=user_data)
recommendations = response.json()

for rec in recommendations:
    print(f"{rec['career_name']}: {rec['match_percentage']:.1f}% match")
    print(f"Confidence: {rec['confidence_level']}")
    print("Justifications:")
    for justification in rec['justifications']:
        print(f"  - {justification}")
    print()
```

## Forward Chaining Algorithm

The system uses forward chaining with these steps:

1. **Fact Assertion**: Convert user input to facts in working memory
2. **Rule Evaluation**: Check which rules can be fired based on current facts  
3. **Conflict Resolution**: Use rule priority and certainty factors
4. **Rule Firing**: Execute applicable rules and update conclusions
5. **CF Combination**: Combine multiple rule certainty factors
6. **Ranking**: Sort careers by final certainty factor scores

## Certainty Factor Formula

```
CF_rule = CF_expert × min(CF_antecedent_conditions)
CF_combined = CF1 + CF2 × (1 - CF1)  // for positive CFs
```

## Development

### Running Tests
```bash
pytest tests/ -v
```

### Code Formatting
```bash
black .
flake8 .
mypy .
```

### API Documentation
Access interactive API docs at `http://localhost:8000/docs` when server is running.

## Key Improvements Over TypeScript Version

1. **Forward Chaining**: Proper rule-based inference instead of simple scoring
2. **Certainty Factors**: Handles uncertainty in both expert knowledge and user input
3. **Comprehensive Rules**: 30+ rules with expert certainty factors
4. **Better Analysis**: Detailed user profile analysis with learning paths
5. **Scalable Architecture**: Easy to add new careers, criteria, and rules
6. **Type Safety**: Full type hints and Pydantic validation
7. **API Documentation**: Auto-generated OpenAPI/Swagger docs

## Configuration

Environment variables can be set in `.env` file:

```
LOG_LEVEL=INFO
MIN_CF_THRESHOLD=0.1
MAX_RECOMMENDATIONS=5
```

## Future Enhancements

- Database integration for user profiles
- Machine learning model integration
- A/B testing for rule effectiveness
- Real-time market data integration
- Multi-language support