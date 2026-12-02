def classify_document(text: str, filename: str = ""):
    text = text.lower()
    filename = filename.lower()

    scores = {
        "Certificate": 0,
        "Resume": 0,
        "Invoice": 0,
        "Academic": 0,
        "Report": 0,
        "Other": 0
    }

    certificate_keywords = {
        "certificate of completion": 5,
        "certificate of participation": 5,
        "certificate of achievement": 5,
        "certificate": 3,
        "issued by": 2,
        "verification code": 2,
        "job simulation": 2
    }

    resume_keywords = {
        "professional summary": 4,
        "technical skills": 3,
        "education": 2,
        "projects": 2,
        "experience": 2,
        "linkedin": 2,
        "github": 2,
        "software developer": 3,
        "python developer": 3,
        "associate software engineer": 3
    }

    invoice_keywords = {
        "invoice number": 5,
        "invoice date": 3,
        "bill to": 4,
        "amount due": 4,
        "total amount": 3,
        "payment due": 3
    }

    academic_keywords = {
        "university": 3,
        "college": 3,
        "semester": 3,
        "department": 2,
        "cgpa": 4,
        "academic": 2,
        "course": 2,
        "grade": 2
    }

    report_keywords = {
        "project report": 5,
        "introduction": 2,
        "methodology": 3,
        "results": 2,
        "conclusion": 2
    }

    keyword_groups = {
        "Certificate": certificate_keywords,
        "Resume": resume_keywords,
        "Invoice": invoice_keywords,
        "Academic": academic_keywords,
        "Report": report_keywords
    }

    for category, keywords in keyword_groups.items():
        for keyword, weight in keywords.items():
            if keyword in text:
                scores[category] += weight

    filename_keywords = {
        "resume": "Resume",
        "cv": "Resume",
        "certificate": "Certificate",
        "invoice": "Invoice",
        "report": "Report"
    }

    for keyword, category in filename_keywords.items():
        if keyword in filename:
            scores[category] += 3

    best_category = max(
        scores,
        key=scores.get
    )

    if scores[best_category] == 0:
        return "Other"

    return best_category


if __name__ == "__main__":
    certificate_text = """
    Sri Harini S
    Data Analytics Job Simulation
    Certificate of Completion
    April 5th, 2026
    Issued by Forage
    Enrolment Verification Code
    """

    resume_text = """
    SRI HARINI S
    Software Developer | Python | REST APIs | FastAPI | SQL
    PROFESSIONAL SUMMARY
    TECHNICAL SKILLS
    EDUCATION
    PROJECTS
    EXPERIENCE
    LinkedIn
    GitHub
    """

    invoice_text = """
    Invoice Number: INV-1001
    Invoice Date: 01-12-2026
    Bill To: ABC Company
    Amount Due: 5000
    """

    academic_text = """
    University
    Department
    Semester
    CGPA
    Grade
    """

    report_text = """
    Project Report
    Introduction
    Methodology
    Results
    Conclusion
    """

    other_text = """
    You are an expert job search assistant
    specialising in the Indian job market.
    Find relevant job openings based on my resume.
    """

    print("Certificate:", classify_document(certificate_text))
    print("Resume     :", classify_document(resume_text))
    print("Invoice    :", classify_document(invoice_text))
    print("Academic   :", classify_document(academic_text))
    print("Report     :", classify_document(report_text))
    print("Other      :", classify_document(other_text))