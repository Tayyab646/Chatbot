def clean_text(value):
    """Convert any value into clean string."""
    if value is None:
        return ""
    return str(value).strip()


def format_price(price):
    """Format price in PKR."""
    try:
        return f"{int(float(price)):,} PKR"
    except Exception:
        return str(price)


def parse_budget(value):
    """Convert user budget input into integer."""
    try:
        value = str(value).replace(",", "").replace("PKR", "").replace("pkr", "").strip()
        return int(float(value))
    except Exception:
        return 0


def parse_ram_choice(choice):
    """Convert RAM option into integer."""
    choice = str(choice).lower()
    if "32" in choice:
        return 32
    if "16" in choice:
        return 16
    if "8" in choice:
        return 8
    return 0


def normalize_purpose(purpose):
    """Normalize purpose text for rules."""
    return str(purpose).strip().lower().replace("-", "/").replace(" ", "_")


def screen_matches(user_choice, display_size):
    """Check if laptop screen size matches user preference."""
    if user_choice == "Any":
        return True

    try:
        size = float(display_size)
    except Exception:
        return False

    if user_choice == "13-14 inch":
        return 13 <= size <= 14.9

    if user_choice == "15-16 inch":
        return 15 <= size <= 16.9

    return True
