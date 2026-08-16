# 🌱 MomFlow AI

> **“When the day changes, the plan changes — not the parent.”**

![Free Version](https://img.shields.io/badge/MomFlow%20AI-100%25%20Free%20Version-brightgreen?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.61%2B-red?style=for-the-badge&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

---

## 📌 Project Title
**MomFlow AI — Free Context-Aware Daily Operating System for Working Moms**

MomFlow AI is a non-linear, context-aware daily operating system designed specifically for working mothers with 6-month-old babies. It includes a **100% Free Version** that runs locally or on Vercel with zero paid API keys required.

---

## 💥 Problem Statement

At **6 months postpartum**, working mothers face an overwhelming convergence of physical, emotional, and cognitive demands:

1. **Returning to Work Full-Time**: Managing meetings, deadlines, and deliverables while coping with sleep deprivation and postpartum brain fog.
2. **Stage 1 Solid Food Weaning**: Introducing baby's first solid foods (single-ingredient purées, 3–5 day allergy observation rules, milk vs solid timing).
3. **Unpredictable Sleep Transitions**: Managing 2.0 to 2.5 hour wake windows as baby transitions from 3 naps to 2.
4. **Guilt-Inducing Productivity Apps**: Traditional to-do list apps treat days as rigid checklists. When a baby cries or a meeting runs late, traditional apps penalize mothers with red notifications:
   * ❌ *"7 tasks remaining"*
   * ❌ *"You are 2 hours behind schedule"*
   * ❌ *"Move failed tasks to tomorrow"*

---

## 💡 Solution

MomFlow AI eliminates cognitive overload and guilt through two core innovations:

### 1. 🍲 The "Pot-in-Pot" Architecture (Rice Pot Method)
Inspired by the culinary *Pot-in-Pot* cooking technique—where separate inner pots cook simultaneously inside one main environment—MomFlow AI organizes life into four synchronized containers:

```
+-----------------------------------------------------------------------+
|                    OUTER CONTEXT & ENERGY ENGINE                      |
|           (Monitors Baby Wake Windows, Mom Energy, Schedule)          |
|                                                                       |
|  +-------------------+  +-------------------+  +-------------------+  |
|  |   💼 WORK POT     |  | 👶 BABY/CARE POT  |  |   🏠 HOME POT     |  |
|  |  15-Min Sprints,  |  |  6M Purée Weaning,|  | Dual 1-Pot Meals, |  |
|  |  Client Deadlines |  |  2.25h Naps, Milk |  | Essential Chores  |  |
|  +-------------------+  +-------------------+  +-------------------+  |
|                         +-------------------+                         |
|                         |    🧘 SELF POT    |                         |
|                         | Hydration Target, |                         |
|                         | 10-Min Micro-Rest |                         |
|                         +-------------------+                         |
+-----------------------------------------------------------------------+
```

---

## 📂 Repository File Index & Structure

```text
├── test_cases.md          # 18 Complete QA Test Cases & Execution Matrix
├── app.py                 # Interactive Streamlit Application
├── planner.py             # Core Context Engine & Rescue Mode Algorithm
├── ai_engine.py           # AI Integration & Offline Fallback Intelligence
├── index.html             # Full Browser Web Application Interface
├── styles.css             # Custom HSL Design Tokens & Responsive Layout
├── app.js                 # Client-side JavaScript State Engine
├── requirements.txt       # Dependencies List
├── .env.example           # Environment Configuration Template
├── README.md              # Project Documentation & QA Strategy
├── RICEPOT.MD             # Technical Specification Document
├── LICENSE                # MIT Open Source License
└── tests/                 # Automated Pytest / Unittest Suite
```

* **💼 Work Pot**: 15-minute micro-sprints, critical deliverables, and meeting buffers.
* **👶 Baby/Care Pot**: Stage 1 weaning purées, 2.0–2.5h wake window sleep sync, bottles, and diaper logs.
* **🏠 Home Pot**: Low-friction essential chores and dual 1-pot meals (steaming baby food on top while cooking mom's rice below).
* **🧘 Self Pot**: Postpartum recovery, hydration tracking (6-8 glasses), and mandatory 10-minute guilt-free micro-rests.

### 2. 🚨 Rescue Mode (1-Click Day Recalculation)
When baby wakes unexpectedly, daycare calls, or a meeting runs late, pressing **🚨 Rescue Mode** instantly recalculates the smallest realistic version of the day:

* **KEEP**: Critical work deadlines, baby feeding, and essential self-care.
* **DEFER**: Non-essential chores (laundry, non-urgent emails).
* **EXPLAIN**: Empathetic AI guidance (*"The day changed. We are not trying to catch up. We freed up 50 minutes to protect the smallest, most useful version of today."*).

### 💚 100% Free Version for Everyone
MomFlow AI contains an **Offline Fallback Engine** that operates with **zero API keys and zero cost**. Every working mother across the globe can use this app completely free!

---

## 🛠 Tech Stack

* **Core Engine & Backend**: Python 3.14, Streamlit 1.61+
* **Web Frontend**: HTML5, Vanilla CSS3 (Custom HSL Tokens & Soothing Palette), JavaScript (ES6+)
* **Testing & QA**: Pytest, Python `unittest`, AI Safety & Constraint Evaluation Suite
* **AI Provider**: OpenAI API (Optional) + **Offline AI Fallback Engine (100% Free & Local)**
* **Deployment & Hosting**: Vercel / GitHub Pages / Local Node Server

---

## 🚀 How to Run

### Option A: Run the Web App (Instant — No Installation Needed!)
Simply double-click **[index.html](file:///c:/Users/Asmita/OneDrive/Documents/Hacathon/index.html)** in your file explorer, OR run:
```bash
npx serve ./
```
Open **`http://localhost:3000`** in any web browser.

### Option B: Run the Streamlit Dashboard
```bash
# 1. Install dependencies
python -m pip install -r requirements.txt

# 2. Run Streamlit App
python -m streamlit run app.py
```
Open **`http://localhost:8501`** in your browser.

### Option C: Run the Automated Test Suite
```bash
python -m unittest tests/test_planner.py tests/test_ai_evaluation.py
```

---

## 🌐 Demo & Vercel Deployment Link

* **Live Demo (Vercel)**: [https://temporary-sonic-neon-oimrqr3.vercel.app](https://temporary-sonic-neon-oimrqr3.vercel.app)
* **GitHub Repository**: [https://github.com/Asmita2810/hackathon](https://github.com/Asmita2810/hackathon)

### How to Deploy to Vercel in 1 Minute:
1. Push this repository to GitHub.
2. Go to [vercel.com](https://vercel.com) and click **"Add New Project"**.
3. Import your GitHub repository.
4. Click **Deploy**! Vercel will automatically serve `index.html` as a live web application worldwide.

---

## 📸 Screenshots & UI Walkthrough

### 1. The Main MomFlow AI Dashboard
```text
+-----------------------------------------------------------------------------------------+
|  🌱 MomFlow AI                                              [ 🚨 Rescue Mode ]  [WM]   |
|  "When the day changes, the plan changes — not the parent."                             |
+-----------------------------------------------------------------------------------------+
|  [ 2h 15m Nap Window ]      [ Carrot Purée (Day 4) ]       [ 0 Deferred Tasks ]       |
+-----------------------------------------------------------------------------------------+
|                                                                                         |
|  💼 WORK POT                              👶 BABY/CARE POT                              |
|  ---------------------------------------  --------------------------------------------  |
|  [x] Review Q3 Executive Summary (30m)   [x] Morning Milk & Carrot Purée (30m)       |
|  [ ] Team Sync Meeting (30m)              [x] Morning Nap 1 (75m)                      |
|  [ ] Clear Inbox & Client Updates (20m)   [ ] Afternoon Milk & Avocado Mash (30m)     |
|                                                                                         |
|  🏠 HOME POT                              🧘 SELF POT                                   |
|  ---------------------------------------  --------------------------------------------  |
|  [ ] Dual 1-Pot Rice Cooker Prep (20m)    [x] Morning Hydration Target (5m)             |
|  [ ] Fold Laundry & Sterilize (30m)       [ ] 10-Min Micro-Rest Window (10m)            |
+-----------------------------------------------------------------------------------------+
```

### 2. 🚨 Rescue Mode Recalculation Alert Banner
```text
+-----------------------------------------------------------------------------------------+
| 🚨 Rescue Mode Active: Day Recalculated                                                |
| Reason: "Baby woke up early from nap crying"                                            |
|                                                                                         |
| 💚 MomFlow AI: Protected 4 essential tasks and deferred 2 optional tasks.              |
| "The day changed. We freed up 50 minutes to protect the smallest, most useful version   |
|  of today."                                                                             |
+-----------------------------------------------------------------------------------------+
```

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
