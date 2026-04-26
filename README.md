# ai-compliance-autopilot
AI-powered tool that identifies which artificial intelligence laws apply to your company based on jurisdiction and use case. Built with Python, Streamlit, and local LLM inference via Ollama.
# ⚖️ AI Compliance Autopilot

Know which AI laws apply to your company in 60 seconds.

AI Compliance Autopilot analyzes your company profile — where you 
operate, how you use AI, and your role — then identifies applicable 
regulations and generates a prioritized compliance action plan.

Powered entirely by local AI. Your data never leaves your machine.

## Coverage
- Illinois — AI Video Interview Act
- Colorado — SB 24-205
- California — AB 302
- Texas — HB 149 (TRAIGA)
- New York State — S. 1169-A
- New York City — Local Law 144
- Utah — SB 149
- Tennessee — ELVIS Act
- Connecticut — Public Act 23-16
- United States Federal — Executive Order 14110
- European Union — AI Act (Regulation 2024/1689)

## Requirements
- Python 3.10+
- [Ollama](https://ollama.com) with Mistral installed
- Windows, Mac, or Linux

## Installation

```bash
git clone https://github.com/YOURUSERNAME/ai-compliance-autopilot
cd ai-compliance-autopilot
pip install streamlit ollama pandas
ollama pull mistral
```

## Usage

```bash
python -m streamlit run ui/app.py
```

Then open your browser at `localhost:8501`.

## Disclaimer
This tool provides informational guidance only. 
It is not legal advice. Always consult a qualified 
attorney before making compliance decisions.

## License
MIT
