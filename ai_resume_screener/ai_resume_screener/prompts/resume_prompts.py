# prompts/resume_prompts.py
# All prompt templates for the Resume Screening System

from langchain.prompts import PromptTemplate

# ─────────────────────────────────────────
# STEP 1: Skill Extraction Prompt
# ─────────────────────────────────────────
skill_extraction_template = """
You are an expert HR analyst. Extract structured information from the resume below.

RESUME:
{resume}

Extract ONLY information explicitly mentioned in the resume. Do NOT assume or hallucinate any skills or experience not present.

Return your response in this exact format:
SKILLS: [comma-separated list of technical skills]
EXPERIENCE_YEARS: [number or 0 if fresher]
TOOLS: [comma-separated list of tools/platforms]
EDUCATION: [highest degree and field]
CERTIFICATIONS: [comma-separated list or None]
"""

skill_extraction_prompt = PromptTemplate(
    input_variables=["resume"],
    template=skill_extraction_template
)

# ─────────────────────────────────────────
# STEP 2: Matching Logic Prompt
# ─────────────────────────────────────────
matching_template = """
You are a technical recruiter. Compare the candidate profile against the job requirements.

JOB DESCRIPTION:
{job_description}

CANDIDATE PROFILE (extracted):
{extracted_profile}

Evaluate the match across these dimensions:
1. Skills Match: Which required skills does the candidate have? Which are missing?
2. Experience Match: Does experience level meet the requirement?
3. Tools Match: Are the required tools present?
4. Bonus Qualifications: Any extra value-add skills?

Return your response in this exact format:
MATCHED_SKILLS: [list matched skills]
MISSING_SKILLS: [list missing skills]
EXPERIENCE_MATCH: [Yes/Partial/No with brief reason]
TOOLS_MATCH: [list matched tools]
BONUS_QUALIFICATIONS: [any extra relevant skills or None]
"""

matching_prompt = PromptTemplate(
    input_variables=["job_description", "extracted_profile"],
    template=matching_template
)

# ─────────────────────────────────────────
# STEP 3: Scoring Prompt
# ─────────────────────────────────────────
scoring_template = """
You are an objective HR scoring system. Assign a fit score based on the match analysis below.

MATCH ANALYSIS:
{match_analysis}

Scoring Criteria:
- Skills coverage (40 points max): Award points proportionally based on how many required skills are matched
- Experience level (25 points max): Full points if requirement met, partial if close, 0 if far off
- Tools familiarity (20 points max): Award points for matched tools
- Bonus qualifications (15 points max): Award points for extra relevant skills

Rules:
- Score must be between 0 and 100
- Do NOT inflate scores. Be realistic and objective.
- A fresher with no relevant skills should score below 25.
- A candidate meeting all requirements should score above 80.

Return your response in this exact format:
SKILLS_SCORE: [0-40]
EXPERIENCE_SCORE: [0-25]
TOOLS_SCORE: [0-20]
BONUS_SCORE: [0-15]
TOTAL_SCORE: [0-100]
"""

scoring_prompt = PromptTemplate(
    input_variables=["match_analysis"],
    template=scoring_template
)

# ─────────────────────────────────────────
# STEP 4: Explanation Prompt
# ─────────────────────────────────────────
explanation_template = """
You are a senior HR consultant. Write a clear, professional explanation for a recruiter explaining this candidate's evaluation.

CANDIDATE NAME: {candidate_name}
TOTAL SCORE: {total_score}/100
MATCH ANALYSIS: {match_analysis}
SCORE BREAKDOWN: {score_breakdown}

Write a 3-5 sentence explanation covering:
1. Overall fit summary
2. Key strengths
3. Key gaps or concerns
4. Hiring recommendation (Strong Hire / Consider / Reject)

Be honest, concise, and professional. Do not fabricate any information not present in the analysis.
"""

explanation_prompt = PromptTemplate(
    input_variables=["candidate_name", "total_score", "match_analysis", "score_breakdown"],
    template=explanation_template
)
