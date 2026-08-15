from flask import Flask, render_template, request
import PyPDF2
from docx import Document

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    resume = request.files.get("resume")
    job_description = request.form.get("job_description", "")

    if not resume:
        return "No resume uploaded!"

    filename = resume.filename.lower()

    # PDF file
    if filename.endswith(".pdf"):
        reader = PyPDF2.PdfReader(resume)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

    # DOCX file
    elif filename.endswith(".docx"):
        document = Document(resume)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    else:
        return "Only PDF and DOCX files are allowed!"

    # Convert text to lowercase
    text_lower = text.lower()
    job_lower = job_description.lower()

    # Skills list
    skills_list = [
        "python",
        "c++",
        "java",
        "javascript",
        "html",
        "css",
        "sql",
        "flask",
        "django",
        "numpy",
        "pandas",
        "machine learning",
        "artificial intelligence",
        "data science",
        "git",
        "github",
        "oop",
        "dsa"
    ]

    # Detect skills
    detected_skills = []

    for skill in skills_list:
        if skill in text_lower:
            detected_skills.append(skill)

    # Missing skills
    missing_skills = []

    for skill in skills_list:
        if skill not in detected_skills:
            missing_skills.append(skill)

    # Job description skills
    job_skills = []

    for skill in skills_list:
        if skill in job_lower:
            job_skills.append(skill)

    # Matching skills
    matching_skills = []

    for skill in job_skills:
        if skill in detected_skills:
            matching_skills.append(skill)

    # Job match percentage
    if len(job_skills) > 0:
        match_percentage = round(
            (len(matching_skills) / len(job_skills)) * 100
        )
    else:
        match_percentage = 0

    # Resume score
    score = 0

    sections = {
        "Education": ["education", "b.tech", "degree"],
        "Skills": ["skills", "python", "java", "c++"],
        "Certifications": ["certification", "certificate", "coursera"],
        "Projects": ["project", "projects"],
        "Experience": ["experience", "internship"],
    }

    for section, keywords in sections.items():
        if any(keyword in text_lower for keyword in keywords):
            score += 20

    # Improvement recommendations
    recommendations = []

    if score < 80:
        recommendations.append(
            "Improve your resume by adding more relevant sections and details."
        )

    if len(detected_skills) < 5:
        recommendations.append(
            "Add more technical skills relevant to your target job."
        )

    if len(matching_skills) < len(job_skills):
        recommendations.append(
            "Consider adding the missing skills mentioned in the job description."
        )

    if "project" not in text_lower:
        recommendations.append(
            "Add relevant projects to demonstrate your practical skills."
        )

    if "certification" not in text_lower:
        recommendations.append(
            "Consider adding relevant certifications to strengthen your resume."
        )

    if not recommendations:
        recommendations.append(
            "Your resume looks good! Keep your skills and projects updated."
        )

    return render_template(
        "result.html",
        score=score,
        resume_text=text,
        skills=detected_skills,
        missing_skills=missing_skills,
        job_match=match_percentage,
        matching_skills=matching_skills,
        recommendations=recommendations
    )


if __name__ == "__main__":
    app.run(debug=True)