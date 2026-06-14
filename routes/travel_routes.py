from flask import Blueprint, render_template, request

from database.db_operations import save_trip, get_all_trips
from models.itinerary_generator import generate_itinerary
from models.budget_calculator import calculate_budget
from services.openai_service import generate_ai_plan
from services.maps_service import get_map_link

travel_bp = Blueprint('travel', __name__)


@travel_bp.route("/")
def home():
    return render_template("index.html")


@travel_bp.route("/generate", methods=["POST"])
def generate():

    destination = request.form.get("destination")
    budget = request.form.get("budget")
    days = request.form.get("days")
    interests = request.form.get("interests")

    save_trip(
        destination,
        budget,
        days,
        interests
    )

    itinerary = generate_itinerary(
        destination,
        days,
        interests
    )

    daily_budget = calculate_budget(
        budget,
        days
    )

    ai_plan = generate_ai_plan(
        destination,
        budget,
        days,
        interests
    )

    map_link = get_map_link(destination)

    return render_template(
        "itinerary.html",
        destination=destination,
        budget=budget,
        days=days,
        interests=interests,
        itinerary=itinerary,
        daily_budget=daily_budget,
        ai_plan=ai_plan,
        map_link=map_link
    )


@travel_bp.route("/history")
def history():

    trips = get_all_trips()

    return render_template(
        "history.html",
        trips=trips
    )


@travel_bp.route("/about")
def about():
    return render_template("about.html")