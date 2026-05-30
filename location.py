import requests

def get_location():
    try:
        lat = input("Enter latitude:13.005829 ")
        lon = input("Enter longitude:77.935796 ")

        maps_link = f"https://www.google.com/maps?q={lat},{lon}"

        return {
            "city": "Exact GPS",
            "maps": maps_link
        }
    except:
        return None
