# main.py
# AI Resume Screening System — Entry Point
# Uses: LangChain + HuggingFace + LangSmith Tracing

import os
from dotenv import load_dotenv

# ── Load environment variables ──────────────────────────────────
load_dotenv()

# ── LangSmith Tracing Setup ─────────────────────────────────────
# To enable tracing, set these in your .env file:
#   LANGCHAIN_TRACING_V2=true
#   LANGCHAIN_API_KEY=your_langsmith_api_key
#   LANGCHAIN_PROJECT=resume-screener
os.environ.setdefault("LANGCHAIN_TRACING_V2", os.getenv("LANGCHAIN_TRACING_V2", "false"))
os.environ.setdefault("LANGCHAIN_PROJECT", os.getenv("LANGCHAIN_PROJECT", "resume-screener"))

from langchain_huggingface import HuggingFaceEndpoint
from data.resumes import JOB_DESCRIPTION, RESUMES
from chains.screening_chain import build_screening_pipeline


def main():
    print("\n" + "="*60)
    print("   AI Resume Screening System")
    print("   Powered by LangChain + HuggingFace")
    print("="*60)

    # ── Initialize HuggingFace LLM ──────────────────────────────
    # Uses HuggingFace Inference API (free tier)
    # Model: Mistral-7B-Instruct (strong instruction-following model)
    hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    if not hf_token:
        raise ValueError(
            "Missing HUGGINGFACEHUB_API_TOKEN. "
            "Please add it to your .env file.\n"
            "Get your free token at: https://huggingface.co/settings/tokens"
        )

    llm = HuggingFaceEndpoint(
        repo_id="mistralai/Mistral-7B-Instruct-v0.2",
        huggingfacehub_api_token=hf_token,
        max_new_tokens=512,
        temperature=0.3,  # Lower = more deterministic/consistent
        task="text-generation",
    )

    print(f"\nLLM loaded: Mistral-7B-Instruct-v0.2")
    print(f"LangSmith Tracing: {os.getenv('LANGCHAIN_TRACING_V2', 'false').upper()}")

    # ── Build the screening pipeline ────────────────────────────
    pipeline = build_screening_pipeline(llm)

    # ── Run pipeline on all 3 resumes ───────────────────────────
    results = []
    for candidate_name, resume_text in RESUMES.items():
        result = pipeline({
            "resume": resume_text,
            "job_description": JOB_DESCRIPTION,
            "candidate_name": candidate_name,
        })
        results.append(result)

    # ── Final Summary ────────────────────────────────────────────
    print("\n\n" + "="*60)
    print("   FINAL SCREENING SUMMARY")
    print("="*60)
    print(f"{'Candidate':<40} {'Score':>6}")
    print("-"*60)
    for r in results:
        print(f"{r['candidate_name']:<40} {r['total_score']:>6}/100")

    print("\n✅ Screening complete!")
    print("   Check your LangSmith dashboard for full pipeline traces.")
    print("   Dashboard: https://smith.langchain.com\n")


if __name__ == "__main__":
    main()
