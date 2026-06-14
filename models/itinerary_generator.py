def generate_itinerary(destination, days, interests):

    days = int(days)

    activities = {
        "Adventure": [
            "Trekking",
            "Camping",
            "Water Sports",
            "Mountain Exploration",
            "Adventure Park Visit"
        ],
        "Nature": [
            "Botanical Garden",
            "Nature Walk",
            "Sunrise Point",
            "Wildlife Sanctuary",
            "Lake Visit"
        ],
        "Historical": [
            "Museum Visit",
            "Historic Fort",
            "Ancient Temple",
            "Cultural Center",
            "Heritage Site"
        ],
        "Food": [
            "Street Food Tour",
            "Local Restaurant Visit",
            "Food Festival",
            "Traditional Cuisine Tasting",
            "Night Market"
        ]
    }

    selected = activities.get(interests, [])

    itinerary = []

    for i in range(days):

        activity = selected[i % len(selected)]

        itinerary.append(
            f"Day {i+1}: {activity} in {destination}"
        )

    return itinerary