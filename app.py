import os
from datetime import datetime, date
from flask import Flask, render_template, session, request, url_for
from dotenv import load_dotenv
from markupsafe import Markup, escape
from models import db
from models.user import User
from models.individual_profile import IndividualProfile
from models.company_profile import CompanyProfile
from models.portfolio_attachment import PortfolioAttachment
from models.application import Application
from models.job_vacancy import JobVacancy
from models.education import Education
from models.employment import Employment
from models.saved_job import SavedJob
from models.followed_company import FollowedCompany
from models.job_alert import JobAlert
from models.notification import Notification
from models.profile_view import ProfileView
from models.training_course import TrainingCourse, TrainingEnrollment
from models.tender import Tender
from models.article import Article
from models.migrate import add_missing_columns
from routes.auth import auth_bp
from routes.portfolio import portfolio_bp
from routes.jobs import jobs_bp
from routes.employer import employer_bp
from routes.cv import cv_bp
from routes.companies import companies_bp
from routes.content import content_bp
from routes.admin import admin_bp
from routes.home import home
from services.security import csrf_token, check_csrf
from services.notifications import unread_count
from constants import lookups
import cli
load_dotenv()


def timeago(value):
    if not value:
        return ""
    seconds = int((datetime.utcnow() - value).total_seconds())
    for unit, size in (("year", 31536000), ("month", 2592000), ("day", 86400), ("hour", 3600), ("minute", 60)):
        if seconds >= size:
            n = seconds // size
            return f"{n} {unit}{'s' if n != 1 else ''} ago"
    return "just now"


def money(value):
    return f"Tk. {int(value):,}" if value not in (None, "") else "—"


def breakable(value):
    """Lets long labels like 'Accounting/Finance' wrap after the slash instead of mid-word."""
    return Markup("/<wbr>").join(escape(part) for part in str(value).split("/"))


def modify_query(**changes):
    """URL of the current page with some query args changed (None removes one).
    Used by filter chips and pagination links."""
    args = request.args.to_dict()
    for key, value in changes.items():
        if value is None:
            args.pop(key, None)
        else:
            args[key] = value
    if "page" not in changes:
        args.pop("page", None)  # changing a filter goes back to page 1
    return url_for(request.endpoint, **(request.view_args or {}), **args)


def create_app():
    app = Flask(__name__)
    # SQLite keeps the project runnable locally. Deployments can override this
    # with DATABASE_URL, for example a PostgreSQL connection string.
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///talent_marketplace.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.config["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY", "").strip()
    app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB uploads

    app.add_url_rule("/", "home", home)
    app.register_blueprint(auth_bp)
    app.register_blueprint(jobs_bp)
    app.register_blueprint(employer_bp)
    app.register_blueprint(cv_bp)
    app.register_blueprint(companies_bp)
    app.register_blueprint(content_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(portfolio_bp)
    db.init_app(app)
    cli.register(app)

    app.before_request(check_csrf)
    app.jinja_env.filters["timeago"] = timeago
    app.jinja_env.filters["money"] = money
    app.jinja_env.filters["breakable"] = breakable

    @app.context_processor
    def inject_globals():
        user_id = session.get("userId")
        return {
            "csrf_token": csrf_token,
            "modify_query": modify_query,
            "unread_notifications": unread_count(user_id) if user_id else 0,
            "today": date.today(),
            **lookups(),
        }

    @app.errorhandler(404)
    def not_found(e):
        return render_template("error.html", code=404, message="We couldn't find that page."), 404

    @app.errorhandler(400)
    def bad_request(e):
        return render_template("error.html", code=400, message=e.description), 400

    @app.errorhandler(413)
    def too_large(e):
        return render_template("error.html", code=413, message="That file is too large (max 10 MB)."), 413

    with app.app_context():
        db.create_all()  # creates tables based on models that exist so far
        add_missing_columns(db)  # upgrades tables created by older versions

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
