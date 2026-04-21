# chains/screening_chain.py
# LangChain LCEL pipeline for resume screening

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from prompts.resume_prompts import (
    skill_extraction_prompt,
    matching_prompt,
    scoring_prompt,
    explanation_prompt,
)


def build_screening_pipeline(llm):
    """
    Builds the full resume screening pipeline using LCEL.
    Pipeline: Extract → Match → Score → Explain
    """

    # Output parser — returns plain text from the LLM
    parser = StrOutputParser()

    # ── Step 1: Skill Extraction Chain ──────────────────────────
    extraction_chain = skill_extraction_prompt | llm | parser

    # ── Step 2: Matching Chain ───────────────────────────────────
    matching_chain = matching_prompt | llm | parser

    # ── Step 3: Scoring Chain ────────────────────────────────────
    scoring_chain = scoring_prompt | llm | parser

    # ── Step 4: Explanation Chain ────────────────────────────────
    explanation_chain = explanation_prompt | llm | parser

    def run_full_pipeline(inputs: dict) -> dict:
        """
        Runs all 4 steps sequentially, passing outputs between steps.
        inputs: { "resume": str, "job_description": str, "candidate_name": str }
        """
        resume = inputs["resume"]
        job_description = inputs["job_description"]
        candidate_name = inputs["candidate_name"]

        print(f"\n{'='*60}")
        print(f"  Processing: {candidate_name}")
        print(f"{'='*60}")

        # Step 1 — Extract skills from resume
        print("\n[Step 1] Extracting skills from resume...")
        extracted_profile = extraction_chain.invoke({"resume": resume})
        print(extracted_profile)

        # Step 2 — Match profile against job description
        print("\n[Step 2] Matching profile against job requirements...")
        match_analysis = matching_chain.invoke({
            "job_description": job_description,
            "extracted_profile": extracted_profile,
        })
        print(match_analysis)

        # Step 3 — Score the candidate
        print("\n[Step 3] Scoring the candidate...")
        score_breakdown = scoring_chain.invoke({"match_analysis": match_analysis})
        print(score_breakdown)

        # Extract total score for explanation step
        total_score = _parse_total_score(score_breakdown)

        # Step 4 — Generate explanation
        print("\n[Step 4] Generating explanation...")
        explanation = explanation_chain.invoke({
            "candidate_name": candidate_name,
            "total_score": total_score,
            "match_analysis": match_analysis,
            "score_breakdown": score_breakdown,
        })
        print(explanation)

        return {
            "candidate_name": candidate_name,
            "extracted_profile": extracted_profile,
            "match_analysis": match_analysis,
            "score_breakdown": score_breakdown,
            "total_score": total_score,
            "explanation": explanation,
        }

    return run_full_pipeline


def _parse_total_score(score_text: str) -> str:
    """Extracts the TOTAL_SCORE value from the scoring output."""
    for line in score_text.splitlines():
        if "TOTAL_SCORE" in line:
            parts = line.split(":")
            if len(parts) > 1:
                return parts[1].strip().split()[0]  # handle "72" or "72/100"
    return "N/A"
