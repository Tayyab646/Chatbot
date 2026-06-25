def build_user_query(user_facts):
    """
    Convert user answers/facts into a natural language query.
    This query is embedded and searched in ChromaDB.
    """
    purpose = user_facts.get("purpose", "General Use")
    budget = user_facts.get("budget", 0)
    ram = user_facts.get("ram_required", "Not sure")
    gpu = user_facts.get("gpu_required", "Not sure")
    battery = user_facts.get("battery_preference", "Medium")
    weight = user_facts.get("weight_preference", "No preference")
    brand = user_facts.get("brand_preference", "Any")
    screen = user_facts.get("screen_preference", "Any")

    query = (
        f"I need a laptop for {purpose}. "
        f"My budget is around {budget} PKR. "
        f"I prefer {ram} RAM. "
        f"Dedicated GPU requirement is {gpu}. "
        f"Battery preference is {battery}. "
        f"Lightweight preference is {weight}. "
        f"Preferred brand is {brand}. "
        f"Preferred screen size is {screen}."
    )

    return query
