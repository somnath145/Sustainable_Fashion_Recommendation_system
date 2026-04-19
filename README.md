# 👗 Sustainable Fashion Recommendation System

## 📌 Overview
The Sustainable Fashion Recommendation System is an AI-powered web application built using Django. It recommends fashion products based on user preferences while promoting sustainable and eco-friendly choices.

The system combines **Machine Learning (KMeans & similarity)** with **LLM-generated explanations (Qwen2.5 via Ollama)** to provide intelligent recommendations.

---

## 🚀 Features
- 🔍 Personalized fashion recommendations
- ♻️ Sustainability-focused filtering
- 📊 Similarity-based ranking
- 🧠 AI-generated explanations using LLM
- 📈 Brand dashboard & analytics
- 💡 Interactive UI

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Machine Learning:** Scikit-learn
- **Database:** SQLite
- **LLM:** Ollama + Qwen2.5:3B + LangChain

---

## 📂 Project Structure

```
FashionRecommendation/
│
├── FashionApp/
│   ├── migrations/
│   ├── static/
│   │   ├── main.js
│   │   └── style.css
│   ├── templates/
│   │   ├── home.html
│   │   ├── recommendation.html
│   │   ├── analysis.html
│   │   ├── brand_dashboard.html
│   │   └── suggestion.html
│   ├── views/
│   │   ├── analyze_views.py
│   │   ├── brand_views.py
│   │   ├── like_views.py
│   │   ├── recommend_views.py
│   │   └── suggestion_views.py
│   ├── ml_utils.py
│   ├── models.py
│   ├── urls.py
│   └── admin.py
│
├── FashionRecommendation/   (Django project settings)
├── media/
├── models/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── venv/
```


---

## ⚙️ Prerequisites

- Python (>= 3.8)
- pip
- Git
- Ollama

---

## 🤖 LLM Setup (IMPORTANT)

This project uses a local LLM via Ollama.

### Step 1: Install Ollama
👉 https://ollama.com/

### Step 2: Pull model
```bash
ollama pull qwen2.5:3b

Step 3: Run model
ollama run qwen2.5:3b

⚠️ Keep it running in background.

🧑‍💻 Local Setup Instructions

1️⃣ Clone repository
git clone https://github.com/somnath145/Sustainable_Fashion_Recommendation_system.git
cd Sustainable_Fashion_Recommendation_system

2️⃣ Create virtual environment
python -m venv venv
Activate:

Windows
venv\Scripts\activate

Mac/Linux
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Apply migrations
python manage.py migrate

5️⃣ Run server
python manage.py runserver

6️⃣ Open in browser
http://127.0.0.1:8000/

🔄 Workflow
User Input → Data Filtering → Feature Extraction → KMeans/Similarity → Ranking → LLM Explanation → Output Display

📊 Key Modules
ml_utils.py → ML logic (KMeans, similarity)
views/ → Feature-wise logic separation
templates/ → UI pages
LLM Integration → Explanation generation using Qwen model

📈 Results
Accurate recommendations using similarity models
LLM improves user understanding with explanations
Promotes sustainable fashion decisions

🔮 Future Improvements
API integration with e-commerce platforms
Deep learning recommendation models
User authentication system
Mobile app version

👨‍💻 Author
Somnath Bhunia
B.Tech CSE (Final Year)

📌 Important Note

Make sure Ollama is running before using recommendation features.

⭐ Support

If you like this project, give it a ⭐ on GitHub!


---
