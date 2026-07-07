# 🌱 Nutrition Gap Bridge Agent

<div align="center">

# 🌱 Nutrition Gap Bridge Agent

**AI-Powered Multi-Agent Nutrition Intelligence System**

Identify nutrition gaps, analyze barriers, generate action plans, recommend affordable recipes, and support healthier communities using a completely offline AI system powered by Ollama and LangChain.

<p>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-00A67E?style=for-the-badge)](https://www.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000?style=for-the-badge)](https://ollama.ai/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector%20Database-4CAF50?style=for-the-badge)](https://github.com/facebookresearch/faiss)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

</p>

### 🌍 Built for Rural Communities • Schools • NGOs • Healthcare Workers

**100% Local AI • Privacy First • No API Cost • Works Offline**

---

[Features](#-features) •
[Architecture](#-architecture) •
[Installation](#-installation) •
[Usage](#-usage) •
[Project Structure](#-project-structure) •
[Tech Stack](#-tech-stack) •
[Contributing](#-contributing)

</div>

---

# 📖 Overview

Nutrition Gap Bridge Agent is an **AI-powered Multi-Agent System** designed to help schools, NGOs, healthcare workers, and underserved communities improve nutritional outcomes.

Instead of simply answering questions, the system deploys multiple specialized AI agents that collaborate to:

- 🔍 Detect nutrition-related barriers
- 📊 Analyze nutritional conditions
- 📋 Generate personalized improvement plans
- 🍽️ Recommend affordable local recipes
- 🛒 Check food availability
- 📈 Track long-term nutrition progress

The entire application runs **completely offline** using **Ollama**, making it ideal for low-resource environments where internet connectivity is limited.

---

# ✨ Features

| Feature | Description |
|----------|-------------|
| 🧠 Multi-Agent AI | Five intelligent agents collaborate together |
| 🔍 Barrier Detection | Identifies root causes of poor nutrition |
| 📋 Action Planning | Step-by-step nutrition improvement roadmap |
| 🍽️ Smart Recipe Generator | Recipes using affordable local ingredients |
| 🛒 Procurement Assistant | Food prices, seasonality, and availability |
| 📈 Progress Tracking | Monitor nutrition improvements over time |
| 🌐 Fully Offline | Runs entirely on Ollama |
| 🔒 Privacy First | No external APIs or cloud dependency |
| ⚡ Fast Response | Local LLM inference |
| 🎨 Modern UI | Beautiful Streamlit interface |

---

# 🚀 Quick Start

## 1️⃣ Clone Repository

```bash
git clone https://github.com/krishnapopat130324-art/nutrition-gap-bridge-agent.git

cd nutrition-gap-bridge-agent
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Install Ollama Model

```bash
ollama pull llama3.2:1b
```

---

## 4️⃣ Start Ollama

```bash
ollama serve
```

---

## 5️⃣ Launch Application

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

---

# ⚙️ Installation

## Prerequisites

- Python 3.10+
- Ollama
- Git

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Packages

```bash
pip install -r requirements.txt
```

---

## Pull Local LLM

```bash
ollama pull llama3.2:1b
```

---

## Start Ollama

```bash
ollama serve
```

---

## Run Streamlit

```bash
streamlit run app.py
```

---

# 💻 Usage

Simply type a nutrition-related question into the application.

---

## Example Prompts

### School Nutrition Analysis

```
Analyze our school menu.

We serve rice and beans every day.

Children often feel tired.
```

---

### Nutrition Staff Training

```
Train our staff on nutrition.

They don't know how to prepare balanced meals.
```

---

### Progress Monitoring

```
Track our nutrition program.

We've been improving nutrition for three months.
```

---

### Affordable Recipe Recommendation

```
Recommend healthy recipes using:

• Rice
• Beans
• Vegetables

Keep the recipes low-cost.
```

---

# 📋 Output

The system generates comprehensive reports including:

| Section | Description |
|----------|-------------|
| 🔍 Barrier Analysis | Nutrition problems and root causes |
| 📋 Action Plan | Practical improvement strategy |
| 🍽️ Recipe Suggestions | Affordable nutritious meals |
| 💡 Recommendations | Actionable nutrition advice |
| 🛒 Food Availability | Local pricing and seasonal foods |
| 📈 Progress Report | Long-term nutrition tracking |

---

# 🏗️ Architecture

```
                        Nutrition Gap Bridge Agent

┌───────────────────────────────────────────────────────────────┐
│                                                               │
│                    Streamlit User Interface                   │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│                  Multi-Agent Orchestration                    │
│                                                               │
├─────────────┬─────────────┬─────────────┬─────────────┬────────┤
│             │             │             │             │        │
│ Barrier     │ Strategy    │ Vision      │ Procurement │Learning│
│ Agent       │ Agent       │ Agent       │ Agent       │Agent   │
│             │             │             │             │        │
├─────────────┴─────────────┴─────────────┴─────────────┴────────┤
│                                                               │
│             LangChain Agent Coordinator                       │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│              Ollama + Llama 3.2 Local LLM                     │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│       FAISS + Sentence Transformers Embeddings               │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

---

# 🤖 AI Agents

## 🔍 Barrier Agent

- Identifies nutrition deficiencies
- Detects underlying causes
- Analyzes community challenges

---

## 📋 Strategy Agent

- Creates action plans
- Prioritizes interventions
- Estimates costs and timelines

---

## 👁️ Vision Agent

- Evaluates meal images
- Identifies missing nutrients
- Suggests healthier alternatives

---

## 🛒 Procurement Agent

- Tracks food availability
- Suggests affordable substitutes
- Monitors seasonal ingredients

---

## 📈 Learning Agent

- Tracks nutrition progress
- Learns from previous reports
- Improves future recommendations

---

# 📂 Project Structure

```
nutrition-gap-bridge-agent/

│
├── app.py
├── core.py
├── agents.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── foods.csv
│   └── sample_data.json
│
├── utils/
│   ├── model_loader.py
│   ├── embeddings.py
│   └── helpers.py
│
├── tests/
│   └── test_agents.py
│
└── assets/
```

---

# 🛠️ Tech Stack

| Component | Technology |
|------------|------------|
| Programming Language | Python 3.10+ |
| Frontend | Streamlit |
| AI Framework | LangChain |
| Local LLM | Ollama |
| Model | Llama 3.2 |
| Vector Database | FAISS |
| Embeddings | Sentence Transformers |
| Version Control | Git |
| Package Manager | pip |

---

# 🌍 Real-World Applications

This project is designed for:

- 🏫 Schools
- 🌾 Rural Communities
- 🏥 Healthcare Workers
- 🤝 NGOs
- 🧒 Child Nutrition Programs
- 🌍 Humanitarian Organizations
- 🏕️ Refugee Camps
- 🍽️ Community Kitchens

---

# 📈 Expected Impact

✅ Better nutrition planning

✅ Affordable meal recommendations

✅ Data-driven decision making

✅ Improved child health

✅ Reduced nutrition gaps

✅ Increased food accessibility

---

# 🧪 Testing

Run unit tests:

```bash
python -m pytest tests/
```

---

# 📞 Author

### 👤 Krishna Popat

---

<div align="center">

## 🌱 Building a healthier future with AI

### Made with ❤️ using Python, Streamlit, LangChain, Ollama & FAISS

**Empowering communities through accessible AI-powered nutrition intelligence.**

⭐ **Don't forget to star the repository if you found it helpful!**

</div>
