tallest_buildings ={
    "Burj Khalifa": "Ηνωμένα Αραβικά Εμιράτα",
    "Merdeka 118": "Μαλαισία",
    "Shanghai Tower": "Κίνα",
    "Makkah Royal Clock Tower": "Σαουδική Αραβία",
    "Ping An Finance Centre": "Κίνα",
    "Lotte World Tower": "Νότια Κορέα",
    "One World Trade Center": "Ηνωμένες Πολιτείες",
    "Guangzhou CTF Finance Centre": "Κίνα",
    "Tianjin CTF Finance Centre": "Κίνα",
    "CITIC Tower": "Κίνα",
    "TAIPEI 101": "Ταϊβάν",
    "Shanghai World Financial Center": "Κίνα",
    "International Commerce Centre": "Χονγκ Κονγκ",
    "Central Park Tower": "Ηνωμένες Πολιτείες",
    "Lakhta Center": "Ρωσία",
    "Landmark 81": "Βιετνάμ",
    "Changsha IFS Tower T1": "Κίνα",
    "The Exchange 106": "Μαλαισία",
    "Petronas Tower 1": "Μαλαισία",
    "Petronas Tower 2": "Μαλαισία",
    "Zifeng Tower": "Κίνα",
    "Suzhou IFS": "Κίνα",
    "The Landmark": "Ηνωμένα Αραβικά Εμιράτα",
    "Wuhan Center": "Κίνα",
    "Guangzhou International Finance Center": "Κίνα",
    "111 West 57th Street": "Ηνωμένες Πολιτείες",
    "KK100": "Κίνα",
    "Nanjing International Youth Cultural Centre Tower 1": "Κίνα",
    "Wuhan Greenland Center": "Κίνα",
    "Dongguan International Trade Center": "Κίνα",
    "Willis Tower": "Ηνωμένες Πολιτείες",
    "KPI Tower": "Σαουδική Αραβία",
    "Kingkey 100": "Κίνα",
    "Guangzhou Twin Towers": "Κίνα",
    "Shun Hing Square": "Κίνα",
    "Eton Place Dalian Tower 1": "Κίνα",
    "Burj Mohammed Bin Rashid": "Ηνωμένα Αραβικά Εμιράτα",
    "Empire State Building": "Ηνωμένες Πολιτείες",
    "Shenzhen Center": "Κίνα",
    "Central Plaza": "Χονγκ Κονγκ"
}
country_buildings = {}
for key, value in tallest_buildings.items():
    if value not in country_buildings:
        country_buildings[value] = [key]
    else:
        country_buildings[value].append(key)
print(country_buildings)

