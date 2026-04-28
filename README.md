# 🤖 FairHire AI – Bias-Free Hiring System

## 🚀 Overview
FairHire AI is a data-driven system that detects and mitigates bias in automated hiring decisions.  
It ensures candidates are selected based on **skills**, not **gender or college background**.

---

## ❗ Problem
Modern hiring systems often inherit bias from historical data:
- Gender discrimination
- College-based preference (IIT/NIT vs Tier 3)
- High-skill candidates getting rejected unfairly

👉 This leads to **unfair hiring decisions** and missed talent.

---

## 💡 Solution
FairHire AI provides:
- 📊 Bias detection (Gender & College)
- ⚖️ Fairness score calculation
- 🛠️ Bias mitigation using skill-based ranking
- 🤖 AI-generated explanation (via Vertex AI Gemini)
- 📄 Downloadable fairness report

---

## 🧠 How It Works

1. Upload hiring dataset (CSV)
2. System analyzes:
   - Selection rates
   - Bias across groups
3. Applies **fair selection logic**
   - Removes demographic influence
   - Ranks candidates by skills
4. Displays:
   - Before vs After comparison
   - Fairness score improvement
   - AI explanation

---

## 📊 Example

### BEFORE (Biased)
- Male candidates selected regardless of skill  
- Female candidates rejected despite higher scores  

### AFTER (Fair)
- Candidates selected purely based on skills  
- Balanced and merit-based hiring  

---

## 🏗️ Tech Stack

- 🐍 Python (Flask)
- 📊 Pandas (data processing)
- 🤖 Vertex AI Gemini
- ☁️ Google Cloud Run (deployment)
- 📈 Chart.js (visualization)
- 📄 ReportLab (PDF reports)

---

## ⚙️ Setup (Local)

```bash
git clone https://github.com/ShivamVerma-SV/fairhire-ai.git
cd fairhire-ai

pip install -r requirements.txt

export PROJECT_ID=your-project-id   # Mac/Linux

python app.py
```
