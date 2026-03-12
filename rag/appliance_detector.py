def detect_appliance(query:str):

    query = query.lower()

    appliances = {
        "Television (TV)":["tv","television"],
        "Washing Machine":["washing machine","washer"],
        " Air Conditioner (AC)":["air conditioner","ac","cooler"],
        "Refrigerator":["refrigerator","freezer","fridge"]
    }
    

    for appliance,keywords in appliances.items():
        for word in keywords:
            if word in query:
                return appliance
    return None