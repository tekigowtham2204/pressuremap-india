<div align="center">

# 🗺️ PressureMap India

### Emotional Audit Tool for Indian College Students

**Not therapy. A structured mirror. Because the pressure is real and the tools are all Western.**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.31+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## 🧠 Why I Built This

> **Every mental health app asks you to "journal your feelings." Try telling that to a 20-year-old in Phagwara whose parents sacrificed their savings for engineering fees and who's being compared to a cousin in Canada.**

The pressure on Indian college students is **three-dimensional** in a way Western wellness tools don't understand:

1. **Academic Axis** — GPA, placements, competitive exams (JEE/GATE/CAT)
2. **Family Axis** — Parental expectations, financial sacrifices, "log kya kahenge"
3. **Social Comparison Axis** — Peers' LinkedIn updates, cousin's abroad package, Instagram highlight reels

PressureMap India doesn't ask you to meditate. It runs a **10-minute conversational intake** that maps your pressure across these three axes, outputs a visual pressure map, and provides **one specific reframe per axis** — not generic advice, but a structural challenge to the assumption driving the pressure.

This isn't therapy. It's a structured mirror built for the specific shape of Indian student pressure.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 💬 **10-min Conversational Intake** | Dynamic follow-ups, not a static form |
| 📊 **3-Axis Pressure Map** | Academic, Family, Social — visualized as radar chart |
| 🔄 **Contextual Reframes** | One structural reframe per pressure axis |
| 🇮🇳 **India-Specific** | Built for Indian student pressure patterns, not Western frameworks |
| 🎮 **Demo Mode** | Works without API keys |

---

## 🚀 Quick Start

```bash
git clone https://github.com/tekigowtham2204/pressuremap-india.git
cd pressuremap-india
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure

```
pressuremap-india/
├── app.py                          # Streamlit conversational UI
├── src/
│   ├── core/
│   │   ├── intake_engine.py       # Conversational intake with dynamic follow-ups
│   │   ├── pressure_mapper.py     # 3-axis pressure scoring
│   │   └── reframe_generator.py   # Contextual reframe generation
│   └── llm/
│       └── base.py               # LLM abstraction
└── requirements.txt
```

---

## 👤 Author

**Gowtham Bhaskar Teki** — Aspiring GenAI Product Manager

- 🔗 [LinkedIn](https://linkedin.com/in/gowthambhaskar)
- 🐙 [GitHub](https://github.com/tekigowtham2204)

---

<div align="center">

*Built because the pressure is real and the tools are all Western.*

</div>
