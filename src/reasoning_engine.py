from src.utils import parse_ram_choice, normalize_purpose, screen_matches


class ReasoningEngine:
    """
    Forward chaining style rule-based reasoning engine.

    It receives:
    - user facts from chatbot answers
    - retrieved laptop facts from ChromaDB

    It returns:
    - scored laptops
    - rules satisfied
    - rules not satisfied
    - final recommendation explanation
    """

    def __init__(self):
        pass

    def convert_user_answers_to_facts(self, answers):
        """
        Convert Streamlit answers into user facts.
        """
        return {
            "purpose": answers.get("purpose", "General Use"),
            "budget": int(answers.get("budget", 0)),
            "ram_required": answers.get("ram_required", "Not sure"),
            "gpu_required": answers.get("gpu_required", "Not sure"),
            "battery_preference": answers.get("battery_preference", "Medium"),
            "weight_preference": answers.get("weight_preference", "No preference"),
            "brand_preference": answers.get("brand_preference", "Any"),
            "screen_preference": answers.get("screen_preference", "Any"),
        }

    def evaluate_laptop(self, laptop, user_facts):
        """
        Apply rules and calculate score.
        """
        meta = laptop["metadata"]

        score = 0
        satisfied = []
        not_satisfied = []

        purpose = normalize_purpose(user_facts.get("purpose", "General Use"))
        budget = int(user_facts.get("budget", 0))
        ram_required_choice = user_facts.get("ram_required", "Not sure")
        ram_required = parse_ram_choice(ram_required_choice)
        gpu_required = user_facts.get("gpu_required", "Not sure")
        battery_preference = user_facts.get("battery_preference", "Medium")
        weight_preference = user_facts.get("weight_preference", "No preference")
        brand_preference = user_facts.get("brand_preference", "Any")
        screen_preference = user_facts.get("screen_preference", "Any")

        price = int(meta.get("price_pkr", 0))
        ram = int(meta.get("ram_gb", 0))
        storage = int(meta.get("storage_gb", 0))
        gpu_type = str(meta.get("gpu_type", "")).lower()
        battery = str(meta.get("battery_life", "")).lower()
        weight = str(meta.get("weight_class", "")).lower()
        brand = str(meta.get("brand", ""))
        display = meta.get("display_size_inch", 0)
        best_for = str(meta.get("best_for", "")).lower()
        category = str(meta.get("category", "")).lower()

        # Rule 1: Budget
        if budget > 0 and price <= budget:
            score += 25
            satisfied.append("Rule: laptop price is within the user budget.")
        else:
            score -= 35
            not_satisfied.append("Rule not satisfied: laptop price is above the user budget.")

        # Rule 2: RAM
        if ram_required == 0:
            score += 5
            satisfied.append("Rule: user is not sure about RAM, so RAM is flexible.")
        elif ram >= ram_required:
            score += 15
            satisfied.append(f"Rule: laptop RAM {ram}GB meets required RAM {ram_required}GB.")
        else:
            score -= 20
            not_satisfied.append(f"Rule not satisfied: laptop RAM {ram}GB is below required RAM {ram_required}GB.")

        # Rule 3: Purpose-specific rules
        if purpose in ["ai/ml", "ai_ml"]:
            if gpu_type == "dedicated" and ram >= 16:
                score += 35
                satisfied.append("Rule: AI/ML purpose needs dedicated GPU and at least 16GB RAM.")
            else:
                score -= 35
                not_satisfied.append("Rule not satisfied: AI/ML needs dedicated GPU and at least 16GB RAM.")

        elif purpose == "gaming":
            if gpu_type == "dedicated" and ram >= 16:
                score += 35
                satisfied.append("Rule: gaming purpose needs dedicated GPU and at least 16GB RAM.")
            else:
                score -= 35
                not_satisfied.append("Rule not satisfied: gaming needs dedicated GPU and at least 16GB RAM.")

        elif purpose == "programming":
            if ram >= 16 and storage >= 512:
                score += 30
                satisfied.append("Rule: programming purpose prefers at least 16GB RAM and 512GB SSD.")
            elif ram >= 8 and storage >= 512:
                score += 15
                satisfied.append("Rule: laptop is acceptable for basic programming.")
            else:
                score -= 15
                not_satisfied.append("Rule not satisfied: programming needs enough RAM and SSD storage.")

        elif purpose == "student":
            if ram >= 8 and price <= max(budget, 150000):
                score += 25
                satisfied.append("Rule: student laptop should be affordable with at least 8GB RAM.")
            else:
                score -= 10
                not_satisfied.append("Rule not satisfied: student laptop should be affordable with at least 8GB RAM.")

        elif purpose == "business":
            if battery in ["good", "excellent"] and weight == "light":
                score += 30
                satisfied.append("Rule: business laptop should have good battery life and lightweight design.")
            else:
                score -= 10
                not_satisfied.append("Rule not satisfied: business laptop should be portable with good battery.")

        elif purpose == "video_editing":
            if gpu_type == "dedicated" and ram >= 16:
                score += 35
                satisfied.append("Rule: video editing needs dedicated GPU and at least 16GB RAM.")
            else:
                score -= 30
                not_satisfied.append("Rule not satisfied: video editing needs dedicated GPU and at least 16GB RAM.")

        else:
            if "general" in best_for or "office" in best_for or "students" in best_for:
                score += 15
                satisfied.append("Rule: laptop is suitable for general use.")
            else:
                score += 5
                satisfied.append("Rule: laptop can be considered for general use.")

        # Rule 4: GPU explicit preference
        if gpu_required == "Yes":
            if gpu_type == "dedicated":
                score += 20
                satisfied.append("Rule: user needs dedicated GPU and laptop has dedicated GPU.")
            else:
                score -= 30
                not_satisfied.append("Rule not satisfied: user needs dedicated GPU but laptop has integrated GPU.")
        elif gpu_required == "No":
            if gpu_type == "integrated":
                score += 8
                satisfied.append("Rule: user does not need dedicated GPU, integrated GPU is acceptable.")
        else:
            score += 3
            satisfied.append("Rule: user is not sure about GPU, so GPU is flexible.")

        # Rule 5: Battery preference
        if battery_preference == "High":
            if battery in ["good", "excellent"]:
                score += 15
                satisfied.append("Rule: user prefers high battery and laptop has good/excellent battery.")
            else:
                score -= 10
                not_satisfied.append("Rule not satisfied: user prefers high battery but laptop battery is not high.")
        elif battery_preference == "Medium":
            if battery in ["medium", "good", "excellent"]:
                score += 8
                satisfied.append("Rule: laptop battery life is acceptable.")
        else:
            score += 2
            satisfied.append("Rule: battery life is not a major requirement.")

        # Rule 6: Weight preference
        if weight_preference == "Yes":
            if weight == "light":
                score += 15
                satisfied.append("Rule: user prefers lightweight laptop and laptop is light.")
            else:
                score -= 10
                not_satisfied.append("Rule not satisfied: user prefers lightweight laptop but laptop is not light.")
        elif weight_preference == "No":
            score += 5
            satisfied.append("Rule: user does not require lightweight laptop.")
        else:
            score += 3
            satisfied.append("Rule: weight has no strict preference.")

        # Rule 7: Brand preference
        if brand_preference != "Any":
            if brand.lower() == brand_preference.lower():
                score += 15
                satisfied.append(f"Rule: laptop brand matches user preference: {brand_preference}.")
            else:
                score -= 5
                not_satisfied.append(f"Rule not satisfied: laptop brand does not match preferred brand {brand_preference}.")
        else:
            score += 3
            satisfied.append("Rule: user has no strict brand preference.")

        # Rule 8: Screen preference
        if screen_matches(screen_preference, display):
            score += 8
            satisfied.append("Rule: laptop screen size matches user preference.")
        else:
            score -= 5
            not_satisfied.append("Rule not satisfied: laptop screen size does not match user preference.")

        # Small semantic boost if purpose text appears in best_for/category
        if purpose.replace("_", " ") in best_for or purpose.replace("_", "/") in best_for or purpose in category:
            score += 10
            satisfied.append("Rule: laptop category/best_for matches the user's purpose.")

        return {
            "laptop": laptop,
            "score": score,
            "satisfied_rules": satisfied,
            "not_satisfied_rules": not_satisfied,
        }

    def recommend(self, retrieved_laptops, user_facts):
        """
        Evaluate and rank all retrieved laptops.
        """
        evaluated = [
            self.evaluate_laptop(laptop, user_facts)
            for laptop in retrieved_laptops
        ]

        evaluated = sorted(evaluated, key=lambda x: x["score"], reverse=True)

        return evaluated
