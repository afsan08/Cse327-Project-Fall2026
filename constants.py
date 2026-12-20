"""
Reference data shared by forms, filters and the home page.
Modelled on the way Bangladeshi job boards group vacancies:
functional categories, special-skilled trades, districts by division,
industries and organisation types.
"""

# (name, Material Symbols icon)
FUNCTIONAL_CATEGORIES = [
    ("Accounting/Finance", "account_balance_wallet"),
    ("Bank/Non-Bank Fin. Institution", "account_balance"),
    ("Supply Chain/Procurement", "local_shipping"),
    ("Education/Training", "school"),
    ("Engineer/Architect", "architecture"),
    ("Garments/Textile", "checkroom"),
    ("HR/Org. Development", "groups"),
    ("Gen Mgt/Admin", "admin_panel_settings"),
    ("Healthcare/Medical", "medical_services"),
    ("Design/Creative", "palette"),
    ("Production/Operation", "precision_manufacturing"),
    ("Hospitality/Travel/Tourism", "flight"),
    ("IT/Telecommunication", "computer"),
    ("Marketing/Sales", "campaign"),
    ("Customer Service/Call Centre", "support_agent"),
    ("Media/Ad./Event Mgt.", "movie"),
    ("Commercial", "storefront"),
    ("Data Entry/Operator/BPO", "keyboard"),
    ("Agro (Plant/Animal/Fisheries)", "agriculture"),
    ("Law/Legal", "gavel"),
    ("Research/Consultancy", "science"),
    ("NGO/Development", "volunteer_activism"),
    ("Pharmaceutical", "medication"),
    ("Others", "category"),
]

SKILLED_CATEGORIES = [
    ("Driver", "directions_car"),
    ("Electrician", "electrical_services"),
    ("Plumber", "plumbing"),
    ("Cook/Chef", "restaurant"),
    ("Security Guard", "security"),
    ("Tailor", "content_cut"),
    ("Mechanic", "build"),
    ("Delivery Man", "delivery_dining"),
    ("Carpenter", "carpenter"),
    ("Housekeeper", "cleaning_services"),
    ("Beautician", "face"),
    ("Sales Representative", "sell"),
]

CATEGORIES = [name for name, _ in FUNCTIONAL_CATEGORIES + SKILLED_CATEGORIES]
CATEGORY_ICONS = dict(FUNCTIONAL_CATEGORIES + SKILLED_CATEGORIES)

DIVISIONS = {
    "Dhaka": ["Dhaka", "Faridpur", "Gazipur", "Gopalganj", "Kishoreganj", "Madaripur",
              "Manikganj", "Munshiganj", "Narayanganj", "Narsingdi", "Rajbari",
              "Shariatpur", "Tangail"],
    "Chattogram": ["Bandarban", "Brahmanbaria", "Chandpur", "Chattogram", "Cox's Bazar",
                   "Cumilla", "Feni", "Khagrachhari", "Lakshmipur", "Noakhali", "Rangamati"],
    "Rajshahi": ["Bogura", "Chapainawabganj", "Joypurhat", "Naogaon", "Natore", "Pabna",
                 "Rajshahi", "Sirajganj"],
    "Khulna": ["Bagerhat", "Chuadanga", "Jashore", "Jhenaidah", "Khulna", "Kushtia",
               "Magura", "Meherpur", "Narail", "Satkhira"],
    "Barishal": ["Barguna", "Barishal", "Bhola", "Jhalokathi", "Patuakhali", "Pirojpur"],
    "Sylhet": ["Habiganj", "Moulvibazar", "Sunamganj", "Sylhet"],
    "Rangpur": ["Dinajpur", "Gaibandha", "Kurigram", "Lalmonirhat", "Nilphamari",
                "Panchagarh", "Rangpur", "Thakurgaon"],
    "Mymensingh": ["Jamalpur", "Mymensingh", "Netrokona", "Sherpur"],
}

ANYWHERE = "Anywhere in Bangladesh"
OVERSEAS = "Overseas"
DISTRICTS = sorted(d for districts in DIVISIONS.values() for d in districts)
LOCATIONS = [ANYWHERE] + DISTRICTS + [OVERSEAS]

INDUSTRIES = [
    "Agro Based Industry",
    "Airline/Travel/Tourism",
    "Architecture/Engineering/Construction",
    "Automobile/Industrial Machine",
    "Bank/Non-Bank Fin. Institution",
    "Education",
    "Electronics/Consumer Durables",
    "Energy/Power/Fuel",
    "Fashion/Garments/Textile",
    "Food & Beverage",
    "Govt./Semi Govt./Autonomous",
    "Hospital/Diagnostic Center",
    "Hotel/Restaurant",
    "Information Technology",
    "Logistics/Transportation",
    "Manufacturing (FMCG)",
    "Media/Advertising/Event",
    "NGO/Development",
    "Pharmaceuticals",
    "Real Estate/Development",
    "Telecommunication",
    "Wholesale/Retail/E-commerce",
    "Others",
]

ORG_TYPES = ["Private Firm/Company", "Government", "Semi-Government", "NGO",
             "International Agency", "Others"]

JOB_NATURES = ["Full Time", "Part Time", "Contractual", "Internship", "Freelance"]
JOB_LEVELS = ["Entry Level", "Mid Level", "Top Level"]

# Existing JobVacancy.roleType values, shown to users as "Workplace"
WORKPLACES = [("on-site", "Work at office"), ("remote", "Work from home"), ("hybrid", "Hybrid")]

EDUCATION_LEVELS = ["SSC/O Level", "HSC/A Level", "Diploma", "Bachelor/Honors", "Masters", "PhD"]
GENDERS = ["Any", "Male", "Female"]
POSTED_WITHIN = [(1, "Today"), (2, "Last 2 days"), (3, "Last 3 days"), (7, "Last 7 days"),
                 (15, "Last 15 days"), (30, "Last 30 days")]

APPLICATION_STATUSES = ["Applied", "Shortlisted", "Interview", "Rejected", "Hired"]
COMPANY_SIZES = ["1-10", "11-50", "51-200", "201-500", "501-1000", "1000+"]

TENDER_TYPES = ["Tender", "EOI"]
TENDER_CATEGORIES = ["Goods", "Works", "Services", "Consultancy"]
TRAINING_MODES = ["Online", "In-person"]
ARTICLE_CATEGORIES = ["CV Writing", "Interview Tips", "Career Growth", "Workplace", "Employer Insights"]


def division_of(district):
    for division, districts in DIVISIONS.items():
        if district in districts:
            return division
    return None


def lookups():
    """Everything templates need for dropdowns, injected via a context processor."""
    return {
        "FUNCTIONAL_CATEGORIES": FUNCTIONAL_CATEGORIES,
        "SKILLED_CATEGORIES": SKILLED_CATEGORIES,
        "CATEGORIES": CATEGORIES,
        "CATEGORY_ICONS": CATEGORY_ICONS,
        "DIVISIONS": DIVISIONS,
        "DISTRICTS": DISTRICTS,
        "LOCATIONS": LOCATIONS,
        "INDUSTRIES": INDUSTRIES,
        "ORG_TYPES": ORG_TYPES,
        "JOB_NATURES": JOB_NATURES,
        "JOB_LEVELS": JOB_LEVELS,
        "WORKPLACES": WORKPLACES,
        "EDUCATION_LEVELS": EDUCATION_LEVELS,
        "GENDERS": GENDERS,
        "POSTED_WITHIN": POSTED_WITHIN,
        "APPLICATION_STATUSES": APPLICATION_STATUSES,
        "COMPANY_SIZES": COMPANY_SIZES,
        "TENDER_TYPES": TENDER_TYPES,
        "TENDER_CATEGORIES": TENDER_CATEGORIES,
        "TRAINING_MODES": TRAINING_MODES,
        "ARTICLE_CATEGORIES": ARTICLE_CATEGORIES,
    }
