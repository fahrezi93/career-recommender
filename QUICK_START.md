# 🚀 Quick Start Guide - Career Recommendation System

## Cara Menjalankan Sistem Baru ini

### 1. **Install Dependencies**
```bash
cd d:\career-recommender\backend
pip install -r requirements.txt
```

### 2. **Start Server**
**Windows:**
```cmd
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Manual:**
```bash
python main.py
```

### 3. **Test API**
- **Server**: http://localhost:8000
- **Docs**: http://localhost:8000/docs
- **Demo**: `python demo.py`

---

## 🧪 **Quick Test**

```python
import requests

# Sample user input
user_data = {
    "academic_scores": {"algoritma": 85, "matematika": 90},
    "academic_confidence": {"algoritma": 0.8, "matematika": 0.9},
    "skill_ratings": {"c_data_analysis": 4, "c_ai_ml": 4},
    "skill_confidence": {"c_data_analysis": 0.9, "c_ai_ml": 0.8},
    "interest_ratings": {"c_analitis": 5, "c_problem_solving": 5},
    "interest_confidence": {"c_analitis": 0.9, "c_problem_solving": 0.9}
}

# Get recommendations
response = requests.post("http://localhost:8000/recommend", json=user_data)
print(response.json())
```

---

## 📝 **Sample Output**

```json
[
  {
    "career_id": "data_scientist",
    "career_name": "Data Scientist", 
    "cf_score": 0.847,
    "confidence_level": "Very High",
    "match_percentage": 84.7,
    "justifications": [
      "Jika kuat matematika, AI/ML, dan data analysis, sangat cocok jadi data scientist (CF: 0.85)",
      "Jika analytical thinking dan algoritma kuat, maka cocok jadi data scientist (CF: 0.80)"
    ],
    "recommended_next_steps": [
      "Fokus mengembangkan skill utama: Python, Machine Learning, Statistics",
      "Mulai membuat portfolio project",
      "Strengthen mathematical and statistical foundation"
    ]
  }
]
```

---

## 🔗 **Integration dengan Frontend**

Update frontend untuk menggunakan API:

```typescript
// Ganti dari knowledge base lokal ke API call
const getRecommendations = async (userInput: UserInput) => {
  const response = await fetch('http://localhost:8000/recommend', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(userInput)
  });
  return response.json();
};
```

---

## ✅ **Sistem Siap Digunakan!**

Sistem Python dengan forward chaining dan certainty factor sudah siap dan berjalan dengan fitur:

- ✅ **9 Career Paths** dengan akurasi tinggi
- ✅ **19 Kriteria** evaluasi komprehensif  
- ✅ **30+ Rules** dengan expert certainty factors
- ✅ **Forward Chaining** inference engine
- ✅ **REST API** ready untuk frontend
- ✅ **Market Insights** terintegrasi
- ✅ **Profile Analysis** detail
- ✅ **Next Steps** recommendations

Sistem ini memberikan rekomendasi karir yang jauh lebih akurat dan explainable dibanding sistem sebelumnya!