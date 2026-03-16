from flask import Blueprint, request, jsonify
from services.recipe_service import get_all_recipes_service, search_recipes_service

recipes_bp = Blueprint("recipes", __name__)

@recipes_bp.route("/recipes", methods=["GET"])
def get_recipes():

    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    data = get_all_recipes_service(page, limit)

    return jsonify({
        "page": page,
        "limit": limit,
        "data": data
    })

@recipes_bp.route("/recipes/search", methods=["GET"])
def search_recipes():

    title = request.args.get("title")
    cuisine = request.args.get("cuisine")

    rating = request.args.get("rating")
    rating_from = request.args.get("rating_from")
    rating_to = request.args.get("rating_to")

    total_time = request.args.get("total_time")
    total_time_from = request.args.get("total_time_from")
    total_time_to = request.args.get("total_time_to")

    calories = request.args.get("calories")
    calories_from = request.args.get("calories_from")
    calories_to = request.args.get("calories_to")

    data = search_recipes_service(
        title, cuisine,
        rating, rating_from, rating_to,
        total_time, total_time_from, total_time_to,
        calories, calories_from, calories_to
    )

    return jsonify({"data": data})