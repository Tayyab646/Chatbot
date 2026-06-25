import pandas as pd

REQUIRED_COLUMNS = [
    "id",
    "brand",
    "model",
    "category",
    "processor",
    "ram_gb",
    "storage_gb",
    "gpu",
    "gpu_type",
    "display_size_inch",
    "battery_life",
    "weight_class",
    "price_pkr",
    "best_for",
    "strengths",
    "limitations",
    "description",
]


def load_laptop_data(csv_path):
    """
    Load laptop data from CSV and validate required columns.
    """
    df = pd.read_csv(csv_path)

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required CSV columns: {missing}")

    # Fill missing values
    df = df.fillna("")

    # Convert numeric columns safely
    numeric_columns = ["id", "ram_gb", "storage_gb", "display_size_inch", "price_pkr"]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    # Make ids string-safe for ChromaDB
    df["id"] = df["id"].astype(int).astype(str)

    return df


def row_to_metadata(row):
    """
    Convert a pandas row into ChromaDB metadata.
    ChromaDB metadata values should be simple types:
    str, int, float, bool.
    """
    return {
        "brand": str(row["brand"]),
        "model": str(row["model"]),
        "category": str(row["category"]),
        "processor": str(row["processor"]),
        "ram_gb": int(row["ram_gb"]),
        "storage_gb": int(row["storage_gb"]),
        "gpu": str(row["gpu"]),
        "gpu_type": str(row["gpu_type"]),
        "display_size_inch": float(row["display_size_inch"]),
        "battery_life": str(row["battery_life"]),
        "weight_class": str(row["weight_class"]),
        "price_pkr": int(row["price_pkr"]),
        "best_for": str(row["best_for"]),
        "strengths": str(row["strengths"]),
        "limitations": str(row["limitations"]),
    }
