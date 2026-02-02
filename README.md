# 🛡️ LLM-Powered Network Intrusion Analyst

This project uses **Llama 3 (via Ollama)** to act as a Senior Network Security Analyst. It audits network flow logs from the **CIC-IDS 2017** dataset, providing human-readable reasoning for why a specific flow is flagged as BENIGN or DDOS.

## 🚀 Features
- **Phase 1:** Data preprocessing and feature selection from PCAP-derived CSVs.
- **Phase 2:** Local LLM inference using Ollama to analyze network telemetry.
- **Phase 3:** Interactive Streamlit Dashboard for comparing ML Ground Truth with LLM reasoning.

## 🛠️ Tech Stack
- **LLM:** Llama 3
- **Inference:** Ollama
- **Dashboard:** Streamlit & Plotly
- **Data:** Pandas & CIC-IDS 2017 Dataset

## 🚦 How to Run
1. **Install Ollama:** [ollama.com](https://ollama.com)
2. **Pull Llama 3:** `ollama pull llama3`
3. **Install Requirements:** `pip install -r requirements.txt`
4. **Run the Dashboard:** `streamlit run src/app.py`

## 📊 Sample Analysis Logic
- **DoS Detection:** Low duration + high packets/s.
- **Benign Patterns:** Small, balanced handshake counts.