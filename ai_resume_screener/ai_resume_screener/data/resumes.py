# data/resumes.py
# Sample resumes for testing the AI Resume Screening System

JOB_DESCRIPTION = """
Position: Data Scientist
Company: TechCorp AI

Requirements:
- 3+ years of experience in data science or machine learning
- Proficiency in Python and data manipulation libraries (Pandas, NumPy)
- Experience with machine learning frameworks (Scikit-learn, TensorFlow, or PyTorch)
- Strong knowledge of statistics and probability
- Experience with SQL and database querying
- Familiarity with data visualization tools (Matplotlib, Seaborn, Plotly)
- Experience with NLP or computer vision is a plus
- Familiarity with cloud platforms (AWS, GCP, or Azure)
- Strong communication skills to present findings to stakeholders
- Experience with version control (Git)

Responsibilities:
- Build and deploy machine learning models
- Perform exploratory data analysis
- Collaborate with engineering and product teams
- Communicate insights to non-technical stakeholders
"""

STRONG_RESUME = """
Name: Priya Sharma
Email: priya.sharma@email.com
Experience: 5 years

Work Experience:
- Senior Data Scientist at DataTech Solutions (3 years)
  * Built recommendation engine using PyTorch improving CTR by 25%
  * Led NLP project for sentiment analysis using BERT
  * Deployed models on AWS SageMaker
- Data Analyst at Analytics Corp (2 years)
  * Performed EDA and built dashboards using Plotly and Tableau

Skills:
- Programming: Python, R, SQL
- Libraries: Pandas, NumPy, Scikit-learn, TensorFlow, PyTorch
- Tools: Git, Docker, AWS SageMaker, Jupyter
- Visualization: Matplotlib, Seaborn, Plotly
- Other: NLP, Computer Vision, Statistics, A/B Testing

Education:
- M.Sc. Data Science, IIT Bangalore, 2019

Certifications:
- AWS Certified Machine Learning Specialty
- Deep Learning Specialization (Coursera)
"""

AVERAGE_RESUME = """
Name: Ravi Kumar
Email: ravi.kumar@email.com
Experience: 2 years

Work Experience:
- Data Analyst at StartupXYZ (2 years)
  * Analyzed sales data using Python and Pandas
  * Created dashboards using Matplotlib
  * Wrote SQL queries for business reporting
  * Experimented with Scikit-learn for basic classification tasks

Skills:
- Programming: Python, SQL
- Libraries: Pandas, NumPy, Scikit-learn
- Tools: Git, Jupyter Notebook
- Visualization: Matplotlib

Education:
- B.Tech Computer Science, VTU, 2022

Certifications:
- Python for Data Science (Coursera)
"""

WEAK_RESUME = """
Name: Arjun Mehta
Email: arjun.mehta@email.com
Experience: 0 years (Fresher)

Work Experience:
- Internship at Local IT Firm (3 months)
  * Helped with basic data entry tasks
  * Used Excel for spreadsheet management

Skills:
- Programming: Basic Python (learned from YouTube)
- Tools: MS Excel, MS Word
- Some knowledge of statistics from college coursework

Education:
- B.Com, Mumbai University, 2024

Projects:
- Built a simple calculator in Python as a college project
"""

RESUMES = {
    "Strong Candidate - Priya Sharma": STRONG_RESUME,
    "Average Candidate - Ravi Kumar": AVERAGE_RESUME,
    "Weak Candidate - Arjun Mehta": WEAK_RESUME,
}
