# AI Resume Screening System 🤖

An AI-powered Resume Screening System built with **LangChain**, **HuggingFace**, and **LangSmith** tracing.

## 📁 Project Structure

```
ai_resume_screener/
├── main.py                  # Entry point — run this
├── requirements.txt         # Dependencies
├── .env.example             # Environment variable template
├── prompts/
│   └── resume_prompts.py    # All PromptTemplates (Extraction, Matching, Scoring, Explanation)
├── chains/
│   └── screening_chain.py   # LCEL pipeline (LangChain Expression Language)
└── data/
    └── resumes.py           # Sample resumes + job description
```

## 🔄 Pipeline Flow

```
Resume + Job Description
        ↓
[Step 1] Skill Extraction    ← Extract: Skills, Experience, Tools
        ↓
[Step 2] Matching Logic      ← Compare against job requirements
        ↓
[Step 3] Scoring (0–100)     ← Objective scoring across 4 dimensions
        ↓
[Step 4] Explanation         ← Human-readable reasoning + recommendation
        ↓
LangSmith Tracing            ← All steps logged and visible
```

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/ai-resume-screener.git
cd ai-resume-screener
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables
```bash
cp .env.example .env
# Edit .env and add your actual API keys
```

### 4. Get your API keys

**HuggingFace (Required):**
- Sign up at https://huggingface.co
- Go to Settings → Access Tokens → New Token (read access is fine)
- Add to `.env` as `HUGGINGFACEHUB_API_TOKEN`

**LangSmith (For tracing — required for submission):**
- Sign up at https://smith.langchain.com
- Go to Settings → API Keys → Create API Key
- Add to `.env` as `LANGCHAIN_API_KEY`
- Set `LANGCHAIN_TRACING_V2=true`

### 5. Run the system
```bash
python main.py
```

## 📊 Scoring Breakdown

| Dimension           | Max Points |
|---------------------|-----------|
| Skills Coverage     | 40        |
| Experience Level    | 25        |
| Tools Familiarity   | 20        |
| Bonus Qualifications| 15        |
| **Total**           | **100**   |

## 🧪 Test Candidates

| Candidate | Type    | Expected Score |
|-----------|---------|---------------|
| Priya Sharma | Strong  | 80–95 |
| Ravi Kumar   | Average | 45–65 |
| Arjun Mehta  | Weak    | 10–25 |

## 🔍 LangSmith Tracing

Once `LANGCHAIN_TRACING_V2=true` is set:
1. Run `python main.py`
2. Visit https://smith.langchain.com
3. Open your project `resume-screener`
4. You'll see 3 runs — one per candidate — with all 4 pipeline steps visible

## 🛠️ Technologies Used

- **Python** — Core language
- **LangChain** — Pipeline orchestration (LCEL)
- **HuggingFace** — Free LLM inference (Mistral-7B)
- **LangSmith** — Tracing and debugging
- **python-dotenv** — Environment variable management
