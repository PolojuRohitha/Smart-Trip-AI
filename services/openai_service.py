# services/openai_service.py

def generate_ai_plan(destination, budget, days, interests):

    return f"""
Trip to {destination}

Budget: ₹{budget}
Duration: {days} Days

Recommended Activities:
- Visit famous landmarks
- Explore local food
- Enjoy cultural attractions

Interest Category:
{interests}
"""