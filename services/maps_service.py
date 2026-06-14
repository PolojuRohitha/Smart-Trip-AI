# services/maps_service.py

def get_map_link(destination):

    destination = destination.replace(" ", "+")

    return f"https://www.google.com/maps/search/{destination}"