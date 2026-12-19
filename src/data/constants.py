# src/data/constants.py
"""Static lookup tables. Verified against the Kaggle files (see step1.md section 7)."""

MEDAL_ORDER = ["Gold", "Silver", "Bronze"]
MEDAL_COLORS = {"Gold": "#D4AF37", "Silver": "#A8A9AD", "Bronze": "#CD7F32"}
GENDER_COLORS = {"Male": "#1f77b4", "Female": "#e377c2"}
OLYMPICS_START = "2024-07-26"          # age reference date

# IOC code (used in the CSVs)  ->  ISO-3166 alpha-3 (needed by Plotly choropleth).
# Apply with ONE pass: df["country_code"].map(lambda c: IOC2ISO.get(c, c)).
# NEVER chain replacements: BRN (Bahrain in IOC) -> BHR, but BRU (Brunei) -> BRN.
IOC2ISO = {
    "GAM": "GMB", "UAE": "ARE", "IRI": "IRN", "MAW": "MWI", "MAS": "MYS", "MTN": "MRT",
    "SKN": "KNA", "CGO": "COG", "PUR": "PRI", "ISV": "VIR", "OMA": "OMN", "LBA": "LBY",
    "ALG": "DZA", "CAY": "CYM", "VIN": "VCT", "BER": "BMU", "ARU": "ABW", "CRO": "HRV",
    "PAR": "PRY", "KUW": "KWT", "GER": "DEU", "VAN": "VUT", "BHU": "BTN", "BAN": "BGD",
    "CAM": "KHM", "LES": "LSO", "VIE": "VNM", "TPE": "TWN", "KOS": "XKX", "FIJ": "FJI",
    "CRC": "CRI", "BUL": "BGR", "MRI": "MUS", "BUR": "BFA", "GRN": "GRD", "BAR": "BRB",
    "SEY": "SYC", "MON": "MCO", "ANT": "ATG", "CHI": "CHL", "NIG": "NER", "CHA": "TCD",
    "NGR": "NGA", "BIZ": "BLZ", "GBS": "GNB", "MGL": "MNG", "ZIM": "ZWE", "IVB": "VGB",
    "GUI": "GIN", "ESA": "SLV", "SOL": "SLB", "SUD": "SDN", "RSA": "ZAF", "INA": "IDN",
    "DEN": "DNK", "ANG": "AGO", "TAN": "TZA", "ZAM": "ZMB", "KSA": "SAU", "TOG": "TGO",
    "HAI": "HTI", "BAH": "BHS", "BRU": "BRN", "URU": "URY", "MAD": "MDG", "POR": "PRT",
    "NEP": "NPL", "HON": "HND", "PLE": "PSE", "SRI": "LKA", "NED": "NLD", "MYA": "MMR",
    "BOT": "BWA", "LAT": "LVA", "TGA": "TON", "NCA": "NIC", "GEQ": "GNQ", "GUA": "GTM",
    "GRE": "GRC", "ASA": "ASM", "SAM": "WSM", "PHI": "PHL", "SUI": "CHE", "SLO": "SVN",
    "BRN": "BHR",
}

# Codes with no ISO country -> no map location. They still count everywhere else.
NO_MAP_CODES = {"AIN": "Individual Neutral Athletes", "EOR": "Refugee Olympic Team"}

# pycountry_convert cannot place these.
CONTINENT_OVERRIDES = {
    "TLS": "Asia", "XKX": "Europe", "KOS": "Europe",
    "AIN": "Neutral / Refugee", "EOR": "Neutral / Refugee",
}

# schedules.csv uses venue names that differ from venues.csv -> map to the venues.csv name.
VENUE_ALIASES = {
    "BMX Stadium": "Saint-Quentin-en-Yvelines BMX Stadium",
    "Champ-de-Mars Arena": "Champ de Mars Arena",
    "Chateauroux Shooting Ctr": "Chateauroux Shooting Centre",
    "La Chapelle Arena": "Porte de La Chapelle Arena",
    "La Concorde 1": "La Concorde", "La Concorde 2": "La Concorde",
    "La Concorde 3": "La Concorde", "La Concorde 4": "La Concorde",
    "Le Bourget Climbing Venue": "Le Bourget Sport Climbing Venue",
    "Le Golf National": "Golf National",
    "National Velodrome": "Saint-Quentin-en-Yvelines Velodrome",
    "Nautical St - Flat water": "Vaires-sur-Marne Nautical Stadium",
    "Nautical St - White water": "Vaires-sur-Marne Nautical Stadium",
    "Roland-Garros Stadium": "Stade Roland-Garros",
    "South Paris Arena 1": "South Paris Arena", "South Paris Arena 4": "South Paris Arena",
    "South Paris Arena 6": "South Paris Arena",
}

# venues.csv has NO coordinates -> hard-code (name -> lat, lon, city, region).
# region: "paris" = Ile-de-France cluster, "france" = other French city, "tahiti" = overseas.
VENUE_COORDS = {
    "Aquatics Centre": (48.9246, 2.3567, "Saint-Denis", "paris"),
    "Bercy Arena": (48.8387, 2.3786, "Paris", "paris"),
    "Bordeaux Stadium": (44.8975, -0.5617, "Bordeaux", "france"),
    "Champ de Mars Arena": (48.8556, 2.2986, "Paris", "paris"),
    "Château de Versailles": (48.8049, 2.1204, "Versailles", "paris"),
    "Chateauroux Shooting Centre": (46.8164, 1.7589, "Châteauroux", "france"),
    "Eiffel Tower Stadium": (48.8556, 2.2906, "Paris", "paris"),
    "Elancourt Hill": (48.7885, 1.9682, "Élancourt", "paris"),
    "Geoffroy-Guichard Stadium": (45.4608, 4.3903, "Saint-Étienne", "france"),
    "Grand Palais": (48.8662, 2.3125, "Paris", "paris"),
    "Hôtel de Ville": (48.8566, 2.3522, "Paris", "paris"),
    "Invalides": (48.8567, 2.3125, "Paris", "paris"),
    "La Beaujoire Stadium": (47.2559, -1.5253, "Nantes", "france"),
    "La Concorde": (48.8656, 2.3212, "Paris", "paris"),
    "Le Bourget Sport Climbing Venue": (48.9425, 2.4296, "Le Bourget", "paris"),
    "Golf National": (48.7544, 2.0739, "Guyancourt", "paris"),
    "Lyon Stadium": (45.7653, 4.9822, "Décines-Charpieu (Lyon)", "france"),
    "Marseille Marina": (43.2669, 5.3696, "Marseille", "france"),
    "Marseille Stadium": (43.2699, 5.3959, "Marseille", "france"),
    "Nice Stadium": (43.7052, 7.1927, "Nice", "france"),
    "North Paris Arena": (48.9737, 2.5155, "Villepinte", "paris"),
    "Parc des Princes": (48.8414, 2.2530, "Paris", "paris"),
    "Paris La Defense Arena": (48.8957, 2.2297, "Nanterre", "paris"),
    "Pierre Mauroy Stadium": (50.6119, 3.1305, "Villeneuve-d'Ascq (Lille)", "france"),
    "Pont Alexandre III": (48.8638, 2.3135, "Paris", "paris"),
    "Porte de La Chapelle Arena": (48.8987, 2.3592, "Paris", "paris"),
    "Stade Roland-Garros": (48.8470, 2.2530, "Paris", "paris"),
    "Saint-Quentin-en-Yvelines BMX Stadium": (48.7863, 2.0343, "Montigny-le-Bretonneux", "paris"),
    "Saint-Quentin-en-Yvelines Velodrome": (48.7880, 2.0350, "Montigny-le-Bretonneux", "paris"),
    "South Paris Arena": (48.8322, 2.2878, "Paris", "paris"),
    "Stade de France": (48.9245, 2.3601, "Saint-Denis", "paris"),
    "Teahupo'o, Tahiti": (-17.8450, -149.2680, "Teahupo'o (Tahiti)", "tahiti"),
    "Trocadéro": (48.8616, 2.2893, "Paris", "paris"),
    "Vaires-sur-Marne Nautical Stadium": (48.8624, 2.6332, "Vaires-sur-Marne", "paris"),
    "Yves-du-Manoir Stadium": (48.9302, 2.2492, "Colombes", "paris"),
}
