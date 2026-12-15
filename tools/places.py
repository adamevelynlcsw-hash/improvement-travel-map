"""Starter lookup lists for the Excel template.

Coordinates are city-level (good enough for a national map). Icons are emoji
so they print and need no image files. Edit freely in the Excel Sites/Cities tabs.
"""

# (Site name, City, State, Lat, Lon, Icon)
VA_SITES = [
    ("Albuquerque VAMC", "Albuquerque", "NM", 35.05, -106.58, "🎈"),
    ("Anchorage VA (Alaska VAHCS)", "Anchorage", "AK", 61.23, -149.74, "🐻"),
    ("Asheville VAMC", "Asheville", "NC", 35.57, -82.50, "⛰️"),
    ("Atlanta VAMC", "Decatur", "GA", 33.80, -84.31, "🍑"),
    ("Augusta VAMC", "Augusta", "GA", 33.47, -82.02, "⛳"),
    ("Bay Pines VAHCS", "Bay Pines", "FL", 27.81, -82.78, "🐬"),
    ("Birmingham VAMC", "Birmingham", "AL", 33.50, -86.80, "🏈"),
    ("Boise VAMC", "Boise", "ID", 43.62, -116.19, "🥔"),
    ("Boston VA (Jamaica Plain)", "Boston", "MA", 42.33, -71.11, "🦞"),
    ("Bronx VAMC", "Bronx", "NY", 40.87, -73.91, "🗽"),
    ("Charleston VAMC", "Charleston", "SC", 32.78, -79.95, "🍤"),
    ("Chicago (Jesse Brown) VAMC", "Chicago", "IL", 41.87, -87.67, "🍕"),
    ("Cleveland VAMC", "Cleveland", "OH", 41.51, -81.61, "🎤"),
    ("Dallas VAMC", "Dallas", "TX", 32.70, -96.76, "🤠"),
    ("Denver (Rocky Mountain) VAMC", "Aurora", "CO", 39.74, -104.84, "🏔️"),
    ("Detroit VAMC", "Detroit", "MI", 42.36, -83.06, "🚗"),
    ("Durham VAMC", "Durham", "NC", 36.01, -78.94, "🏀"),
    ("Fargo VAMC", "Fargo", "ND", 46.89, -96.80, "🦬"),
    ("Gainesville VAMC", "Gainesville", "FL", 29.64, -82.34, "🐊"),
    ("Honolulu VAMC", "Honolulu", "HI", 21.36, -157.89, "🌺"),
    ("Houston VAMC", "Houston", "TX", 29.70, -95.39, "🚀"),
    ("Indianapolis VAMC", "Indianapolis", "IN", 39.78, -86.18, "🏁"),
    ("Kansas City VAMC", "Kansas City", "MO", 39.07, -94.53, "🍖"),
    ("Las Vegas VAMC", "North Las Vegas", "NV", 36.27, -115.18, "🎰"),
    ("Little Rock VAMC", "Little Rock", "AR", 34.74, -92.32, "💎"),
    ("Louisville VAMC", "Louisville", "KY", 38.24, -85.70, "🐎"),
    ("Memphis VAMC", "Memphis", "TN", 35.14, -90.03, "🎺"),
    ("Miami VAMC", "Miami", "FL", 25.79, -80.21, "🌴"),
    ("Milwaukee VAMC", "Milwaukee", "WI", 43.02, -87.98, "🧀"),
    ("Minneapolis VAMC", "Minneapolis", "MN", 44.90, -93.20, "❄️"),
    ("Nashville VAMC", "Nashville", "TN", 36.14, -86.80, "🎸"),
    ("New Orleans VAMC", "New Orleans", "LA", 29.96, -90.08, "🎷"),
    ("Oklahoma City VAMC", "Oklahoma City", "OK", 35.48, -97.50, "🌪️"),
    ("Omaha VAMC", "Omaha", "NE", 41.24, -96.01, "🌽"),
    ("Orlando VAMC (Lake Nona)", "Orlando", "FL", 28.37, -81.27, "🎢"),
    ("Philadelphia VAMC", "Philadelphia", "PA", 39.95, -75.20, "🔔"),
    ("Phoenix VAMC", "Phoenix", "AZ", 33.50, -112.07, "🌵"),
    ("Pittsburgh VAMC", "Pittsburgh", "PA", 40.44, -79.96, "🌉"),
    ("Portland VAMC", "Portland", "OR", 45.50, -122.68, "🌲"),
    ("Richmond VAMC", "Richmond", "VA", 37.50, -77.46, "📜"),
    ("Salt Lake City VAMC", "Salt Lake City", "UT", 40.75, -111.84, "⛷️"),
    ("San Antonio VAMC", "San Antonio", "TX", 29.51, -98.58, "🏰"),
    ("San Diego VAMC", "San Diego", "CA", 32.88, -117.23, "🌊"),
    ("San Francisco VAMC", "San Francisco", "CA", 37.78, -122.50, "🌁"),
    ("Seattle VAMC (Puget Sound)", "Seattle", "WA", 47.56, -122.31, "☕"),
    ("St. Louis VAMC", "St. Louis", "MO", 38.63, -90.23, "🍺"),
    ("Tampa VAMC (James A. Haley)", "Tampa", "FL", 28.06, -82.43, "🏴‍☠️"),
    ("Washington DC VAMC", "Washington", "DC", 38.93, -77.01, "🏛️"),
    ("West LA VAMC", "Los Angeles", "CA", 34.05, -118.45, "🎬"),
    ("West Palm Beach VAMC", "West Palm Beach", "FL", 26.78, -80.11, "🏖️"),
]

# Extra home cities that are not VA site cities. (City, State, Lat, Lon, Icon)
EXTRA_CITIES = [
    ("Austin", "TX", 30.27, -97.74, "🦇"),
    ("Baltimore", "MD", 39.29, -76.61, "🦀"),
    ("Charlotte", "NC", 35.23, -80.84, "👑"),
    ("Columbus", "OH", 39.96, -83.00, "🌰"),
    ("Jacksonville", "FL", 30.33, -81.66, "🐆"),
    ("Raleigh", "NC", 35.78, -78.64, "🌳"),
    ("Sacramento", "CA", 38.58, -121.49, "🍐"),
    ("Tallahassee", "FL", 30.44, -84.28, "🍊"),
    ("Orlando", "FL", 28.54, -81.38, "🎢"),
    ("Decatur", "GA", 33.77, -84.30, "🍑"),
]


def all_cities():
    seen, out = set(), []
    for _, city, st, lat, lon, icon in VA_SITES:
        key = f"{city}, {st}"
        if key not in seen:
            seen.add(key)
            out.append((key, lat, lon, icon))
    for city, st, lat, lon, icon in EXTRA_CITIES:
        key = f"{city}, {st}"
        if key not in seen:
            seen.add(key)
            out.append((key, lat, lon, icon))
    return sorted(out)


# Fallback coordinates/icons for places added in the workbook without Lat/Lon.
# Key: "City, ST". (Lat, Lon, Icon)
FILL = {
    "Hampton, VA": (37.02, -76.33, "⚓"),
    "Big Spring, TX": (32.25, -101.48, "🛢️"),
    "Roseburg, OR": (43.22, -123.36, "🎣"),
    "White City, OR": (42.44, -122.86, "🍐"),
    "Lake City, FL": (30.19, -82.64, "🐢"),
    "Manchester, NH": (42.99, -71.46, "🍁"),
    "North Chicago, IL": (42.31, -87.85, "⛵"),
    "Wilmington, DE": (39.74, -75.55, "🐔"),
    "Walla Walla, WA": (46.06, -118.34, "🧅"),
    "Baltimore, MD": (39.29, -76.61, "🦀"),
    "Titusville, FL": (28.61, -80.81, "🚀"),
    "Viera, FL": (28.25, -80.73, "🦩"),
    "Altoona, PA": (40.52, -78.39, "🚂"),
    "Lexington, KY": (38.04, -84.50, "🐎"),
}
