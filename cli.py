"""
Command-line helpers:
    flask --app app create-admin            create an admin account
    flask --app app seed-demo               fill an empty site with demo data
"""
import random
from datetime import date, datetime, timedelta
import click
from werkzeug.security import generate_password_hash
from models import db
from models.user import User
from models.job_vacancy import JobVacancy
from models.education import Education
from models.employment import Employment
from models.training_course import TrainingCourse
from models.tender import Tender
from models.article import Article
from patterns.user_factory import IndividualUserCreator, CompanyUserCreator

DEMO_PASSWORD = "demo1234"

# Fictional organisations used only for demo data
DEMO_COMPANIES = [
    ("Padma Soft Ltd.", "Information Technology", "Private Firm/Company", "Dhaka", "201-500"),
    ("Meghna Garments & Textiles", "Fashion/Garments/Textile", "Private Firm/Company", "Gazipur", "1000+"),
    ("Karnaphuli Shipping Lines", "Logistics/Transportation", "Private Firm/Company", "Chattogram", "501-1000"),
    ("Shapla Development Foundation", "NGO/Development", "NGO", "Dhaka", "201-500"),
    ("Sundarban Agro Industries", "Agro Based Industry", "Private Firm/Company", "Khulna", "51-200"),
    ("Jamuna Care Hospital", "Hospital/Diagnostic Center", "Private Firm/Company", "Rajshahi", "201-500"),
    ("Surma Tea & Beverages", "Food & Beverage", "Private Firm/Company", "Sylhet", "501-1000"),
    ("Teesta Finance PLC", "Bank/Non-Bank Fin. Institution", "Private Firm/Company", "Dhaka", "1000+"),
]

# title, category, skills, salary range (Tk), min experience, level, company index
DEMO_JOBS = [
    ("Senior Software Engineer (Python)", "IT/Telecommunication", "Python, Django, PostgreSQL, REST", (90000, 140000), 4, "Mid Level", 0),
    ("Junior Frontend Developer", "IT/Telecommunication", "JavaScript, React, CSS, HTML", (35000, 50000), 0, "Entry Level", 0),
    ("DevOps Engineer", "IT/Telecommunication", "Docker, Kubernetes, AWS, Linux", (80000, 120000), 3, "Mid Level", 0),
    ("UI/UX Designer", "Design/Creative", "Figma, Prototyping, User Research", (45000, 70000), 2, "Mid Level", 0),
    ("QA Engineer", "IT/Telecommunication", "Selenium, Manual Testing, Python", (40000, 60000), 1, "Entry Level", 0),
    ("Merchandiser", "Garments/Textile", "Merchandising, Buyer Communication, Costing", (35000, 55000), 2, "Mid Level", 1),
    ("Production Manager", "Garments/Textile", "Production Planning, Lean, Compliance", (90000, 130000), 7, "Top Level", 1),
    ("Industrial Engineer", "Engineer/Architect", "Time Study, Line Balancing, GSD", (40000, 60000), 1, "Entry Level", 1),
    ("Compliance Officer", "HR/Org. Development", "Social Compliance, Audit, Labour Law", (40000, 60000), 3, "Mid Level", 1),
    ("Logistics Executive", "Supply Chain/Procurement", "Shipping, Documentation, Excel", (30000, 45000), 1, "Entry Level", 2),
    ("Commercial Officer", "Commercial", "LC, Import/Export, Banking", (40000, 60000), 3, "Mid Level", 2),
    ("Marine Engineer", "Engineer/Architect", "Marine Engines, Maintenance, Safety", (100000, 160000), 5, "Mid Level", 2),
    ("Program Officer - Education", "NGO/Development", "Project Management, M&E, Reporting", (50000, 70000), 3, "Mid Level", 3),
    ("Field Facilitator", "NGO/Development", "Community Mobilisation, Training", (22000, 30000), 0, "Entry Level", 3),
    ("Monitoring & Evaluation Specialist", "Research/Consultancy", "M&E, SPSS, Data Analysis, Reporting", (80000, 110000), 5, "Mid Level", 3),
    ("Accounts Officer", "Accounting/Finance", "Tally, VAT, Excel, Bookkeeping", (30000, 45000), 2, "Entry Level", 3),
    ("Agronomist", "Agro (Plant/Animal/Fisheries)", "Crop Science, Field Trials", (40000, 60000), 2, "Mid Level", 4),
    ("Sales Representative", "Sales Representative", "Field Sales, Negotiation", (18000, 25000), 0, "Entry Level", 4),
    ("Driver (Light Vehicle)", "Driver", "Driving Licence, Route Knowledge", (16000, 22000), 2, "Entry Level", 4),
    ("Staff Nurse", "Healthcare/Medical", "Patient Care, BNMC Registration", (25000, 35000), 1, "Entry Level", 5),
    ("Medical Officer", "Healthcare/Medical", "MBBS, BMDC Registration, Emergency Care", (60000, 90000), 1, "Mid Level", 5),
    ("Front Desk Executive", "Customer Service/Call Centre", "Customer Service, MS Office, English", (20000, 28000), 0, "Entry Level", 5),
    ("Brand Manager", "Marketing/Sales", "Brand Strategy, Digital Marketing, Market Research", (90000, 130000), 5, "Mid Level", 6),
    ("Territory Sales Officer", "Marketing/Sales", "FMCG Sales, Distribution, Negotiation", (30000, 45000), 1, "Entry Level", 6),
    ("Quality Control Chemist", "Production/Operation", "Lab Testing, HACCP, ISO 22000", (35000, 50000), 2, "Entry Level", 6),
    ("Electrician", "Electrician", "Industrial Wiring, Maintenance", (18000, 26000), 2, "Entry Level", 6),
    ("Relationship Manager - SME", "Bank/Non-Bank Fin. Institution", "Credit Analysis, Sales, SME Banking", (60000, 90000), 3, "Mid Level", 7),
    ("Credit Risk Analyst", "Accounting/Finance", "Financial Analysis, Excel, Risk Management", (55000, 80000), 2, "Mid Level", 7),
    ("Data Analyst", "IT/Telecommunication", "SQL, Python, Power BI, Excel", (50000, 75000), 1, "Entry Level", 7),
    ("HR Executive", "HR/Org. Development", "Recruitment, Payroll, HRIS", (35000, 50000), 2, "Entry Level", 7),
    ("Internship - Software Engineering", "IT/Telecommunication", "Python, JavaScript, Git", (10000, 15000), 0, "Entry Level", 0),
    ("Security Guard", "Security Guard", "Security, Night Shift", (12000, 16000), 0, "Entry Level", 2),
]

DEMO_ARTICLES = [
    ("How to write a CV that gets shortlisted", "CV Writing",
     "Recruiters spend seconds on a first read. Make those seconds count.",
     "Start with a two-line career objective tailored to the job. List your most recent experience first, "
     "and under each role write three or four achievements with numbers rather than duties.\n\n"
     "Keep the CV to two pages, use a clear photo, and make sure your phone number and email are correct. "
     "Finally, attach portfolio items — certificates, project links and work samples — so employers can "
     "see proof of what you claim."),
    ("Ten interview questions you should practise", "Interview Tips",
     "Prepare short, specific stories for the questions every interviewer asks.",
     "Tell me about yourself; why do you want this job; describe a challenge you solved; what are your "
     "salary expectations; where do you see yourself in five years; tell me about a time you failed; "
     "how do you handle pressure; why are you leaving your current job; what do you know about us; "
     "do you have any questions for us.\n\nUse the STAR method — Situation, Task, Action, Result — and "
     "keep each answer under two minutes."),
    ("Negotiating your first salary", "Career Growth",
     "Research the market, know your minimum, and negotiate the whole package.",
     "Look at similar jobs on this site to find a realistic range. Give a range rather than a single number, "
     "with your target near the bottom. Remember that festival bonuses, provident fund, transport and "
     "training are part of the offer too."),
    ("What employers look for in a portfolio", "Employer Insights",
     "A portfolio turns claims on a CV into evidence.",
     "Employers value a few strong, relevant pieces over many weak ones. Give each item a clear title, "
     "explain your role and the result, and keep sensitive work visible only to verified companies."),
]


def register(app):
    @app.cli.command("create-admin")
    @click.option("--email", prompt=True)
    @click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
    def create_admin(email, password):
        """Create an admin account (admins verify companies, feature jobs, manage content)."""
        email = email.strip().lower()
        if User.query.filter_by(email=email).first():
            raise click.ClickException("A user with that email already exists.")
        db.session.add(User(email=email, passwordHash=generate_password_hash(password), userType="admin"))
        db.session.commit()
        click.echo(f"Admin {email} created.")

    @app.cli.command("seed-demo")
    def seed_demo():
        """Fill the site with fictional demo companies, jobs, training, tenders and articles."""
        if User.query.filter_by(email="hr@padma-soft.demo").first():
            click.echo("Demo data already exists — nothing to do.")
            return

        rng = random.Random(42)
        companies = []
        for name, industry, org_type, district, size in DEMO_COMPANIES:
            slug = name.lower().replace("&", "and").replace(".", "").split()
            email = f"hr@{'-'.join(slug[:2])}.demo"
            _, company = CompanyUserCreator().create_user_and_profile(
                email, DEMO_PASSWORD, "company", companyName=name, industry=industry)
            company.orgType = org_type
            company.district = district
            company.companySize = size
            company.foundedYear = rng.randint(1985, 2018)
            company.address = f"{rng.randint(1, 120)} Main Road, {district}"
            company.description = (f"{name} is a leading {industry.lower()} organisation based in {district}, "
                                   f"committed to growing local talent.")
            company.verificationStatus = "pending" if len(companies) == 4 else "verified"
            companies.append(company)

        now = datetime.utcnow()
        for i, (title, category, skills, (low, high), exp, level, company_index) in enumerate(DEMO_JOBS):
            company = companies[company_index]
            nature = "Internship" if title.startswith("Internship") else ("Contractual" if i % 9 == 0 else "Full Time")
            db.session.add(JobVacancy(
                companyId=company.companyId, title=title, category=category, skills=skills,
                location=company.district if i % 4 else rng.choice(["Dhaka", "Chattogram", "Gazipur", "Narayanganj"]),
                jobNature=nature, jobLevel=level, roleType=rng.choice(["on-site", "on-site", "hybrid", "remote"]),
                vacancies=rng.randint(1, 5), experienceMin=exp, experienceMax=exp + 3 if exp else None,
                education="Bachelor degree in a relevant subject" if exp else "HSC or above",
                jobContext=f"{company.companyName} is expanding and looking for a {title}.",
                responsibilities=f"Deliver day-to-day work as {title}.\nCollaborate with the team.\nReport progress to the line manager.",
                requirements=f"Skills: {skills}.\nGood communication in Bangla and English.",
                benefits="Festival bonus (2)\nProvident fund\nYearly salary review\nLunch facility",
                salaryMin=low, salaryMax=high, salaryNegotiable=(i % 7 == 0), gender="Any",
                deadline=date.today() + timedelta(days=rng.randint(2, 30)),
                postedDate=now - timedelta(days=rng.randint(0, 12), hours=rng.randint(0, 23)),
                isFeatured=(i % 3 == 0), viewCount=rng.randint(20, 900), status="open",
            ))

        seeker, profile = IndividualUserCreator().create_user_and_profile(
            "seeker@demo.test", DEMO_PASSWORD, "individual", fullName="Nusrat Jahan")
        profile.headline = "Python developer | Data enthusiast"
        profile.phone = "01700-000000"
        profile.district = "Dhaka"
        profile.gender = "Female"
        profile.dateOfBirth = date(1998, 5, 14)
        profile.nationality = "Bangladeshi"
        profile.careerObjective = "To build reliable software products in a team that values learning."
        profile.totalExperience = 2
        profile.experienceLevel = "mid"
        profile.expectedSalary = 60000
        profile.preferredCategory = "IT/Telecommunication"
        profile.preferredLocation = "Dhaka"
        profile.preferredJobNature = "Full Time"
        profile.skills = "Python, Django, SQL, JavaScript, Git"
        profile.languages = "Bangla, English"
        profile.highestEducation = "Bachelor/Honors"
        profile.lastUpdated = now
        db.session.add(Education(profileId=profile.profileId, level="Bachelor/Honors", degree="BSc in CSE",
                                 institution="University of Dhaka", result="CGPA 3.55 out of 4", passingYear=2021))
        db.session.add(Employment(profileId=profile.profileId, companyName="Bright Pixel Studio",
                                  designation="Junior Software Engineer", startDate=date(2022, 1, 1),
                                  isCurrent=True, responsibilities="Built REST APIs with Django."))

        trainings = [
            ("Professional CV Writing & Interview Skills", "HR/Org. Development", "Online", 7, 1500),
            ("Advanced Excel for Business", "Accounting/Finance", "In-person", 12, 4500),
            ("Digital Marketing Fundamentals", "Marketing/Sales", "Online", 20, 3000),
            ("Merchandising in the Apparel Industry", "Garments/Textile", "In-person", 25, 6000),
        ]
        for title, category, mode, days, fee in trainings:
            db.session.add(TrainingCourse(
                title=title, category=category, mode=mode, trainer="Industry practitioner",
                venue="Live online class" if mode == "Online" else "Training Centre, Dhaka",
                startDate=date.today() + timedelta(days=days), duration="4 sessions, 12 hours",
                fee=fee, seats=30, description=f"A practical short course: {title}.",
            ))

        for org, title, kind, category in [
            ("Shapla Development Foundation", "Procurement of laptops and accessories", "Tender", "Goods"),
            ("Karnaphuli Shipping Lines", "Warehouse renovation works", "Tender", "Works"),
            ("Shapla Development Foundation", "EOI for baseline survey consultancy", "EOI", "Consultancy"),
            ("Teesta Finance PLC", "Security services for branch offices", "Tender", "Services"),
        ]:
            company = next((c for c in companies if c.companyName == org), None)
            db.session.add(Tender(
                companyId=company.companyId if company else None, organization=org, title=title,
                tenderType=kind, category=category, location=company.district if company else "Dhaka",
                description=f"{org} invites sealed proposals: {title}.",
                deadline=date.today() + timedelta(days=rng.randint(5, 25)),
            ))

        for title, category, summary, body in DEMO_ARTICLES:
            db.session.add(Article(title=title, category=category, summary=summary, body=body))

        db.session.commit()
        click.echo(f"Seeded {len(companies)} companies, {len(DEMO_JOBS)} jobs, demo seeker, "
                   f"training, tenders and articles.")
        click.echo(f"Log in as seeker@demo.test or hr@padma-soft.demo with password '{DEMO_PASSWORD}'.")
