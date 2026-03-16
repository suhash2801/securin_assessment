import json
import math
import sys
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "recipe_app"
COLLECTION_NAME = "recipes"

def clean_numeric(value):

    if value is None:
        return None

    if isinstance(value, float) and math.isnan(value):
        return None

    if isinstance(value, str) and value.lower() == "nan":
        return None

    return value


def transform_recipe(recipe):


    return {
        "cuisine": recipe.get("cuisine"),
        "title": recipe.get("title"),
        "rating": clean_numeric(recipe.get("rating")),
        "prep_time": clean_numeric(recipe.get("prep_time")),
        "cook_time": clean_numeric(recipe.get("cook_time")),
        "total_time": clean_numeric(recipe.get("total_time")),
        "description": recipe.get("description"),
        "nutrients": recipe.get("nutrients", {}),
        "serves": recipe.get("serves")
    }

def load_json_to_mongo(json_path):

    # Mongo connection
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    print("Connected to MongoDB")

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    documents = []

    for recipe in data.values():
        doc = transform_recipe(recipe)
        documents.append(doc)

    if documents:
        result = collection.insert_many(documents)
        print(f"Inserted {len(result.inserted_ids)} recipes")

    else:
        print("No data found in JSON")
if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python load_recipes_to_mongo.py <json_file_path>")
        sys.exit(1)

    json_file_path = sys.argv[1]

    load_json_to_mongo(json_file_path)