from db import db
from config import COLLECTION_NAME
import re

collection = db[COLLECTION_NAME]


def get_all_recipes_service(page, limit):

    skip = (page - 1) * limit

    pipeline = [
        {"$sort": {"rating": -1}},
        {"$skip": skip},
        {"$limit": limit},
        {
            "$project": {
                "_id": 0,
                "cuisine": 1,
                "title": 1,
                "rating": 1,
                "prep_time": 1,
                "cook_time": 1,
                "total_time": 1,
                "description": 1,
                "nutrients": 1,
                "serves": 1
            }
        }
    ]

    return list(collection.aggregate(pipeline))


import re

def search_recipes_service(
    title, cuisine,
    rating, rating_from, rating_to,
    total_time, total_time_from, total_time_to,
    calories, calories_from, calories_to
):

    match = {}

    # TEXT FILTERS
    if title:
        match["title"] = {"$regex": title, "$options": "i"}

    if cuisine:
        match["cuisine"] = {"$regex": cuisine, "$options": "i"}

    # RATING FILTER
    if rating:
        match["rating"] = float(rating)

    else:
        rating_filter = {}
        if rating_from:
            rating_filter["$gte"] = float(rating_from)
        if rating_to:
            rating_filter["$lte"] = float(rating_to)

        if rating_filter:
            match["rating"] = rating_filter

    # TOTAL TIME FILTER
    if total_time:
        match["total_time"] = int(total_time)

    else:
        time_filter = {}
        if total_time_from:
            time_filter["$gte"] = int(total_time_from)
        if total_time_to:
            time_filter["$lte"] = int(total_time_to)

        if time_filter:
            match["total_time"] = time_filter

    pipeline = []

    if match:
        pipeline.append({"$match": match})

    # CALORIES FILTER (because stored as "389 kcal")
    if calories or calories_from or calories_to:

        pipeline.append({
            "$addFields": {
                "calories_num": {
                    "$toInt": {
                        "$arrayElemAt": [
                            {"$split": ["$nutrients.calories", " "]},
                            0
                        ]
                    }
                }
            }
        })

        cal_filter = {}

        if calories:
            cal_filter["$eq"] = int(re.findall(r'\d+', calories)[0])

        else:
            if calories_from:
                cal_filter["$gte"] = int(calories_from)

            if calories_to:
                cal_filter["$lte"] = int(calories_to)

        if cal_filter:
            pipeline.append({"$match": {"calories_num": cal_filter}})

    pipeline.append({
        "$project": {
            "_id": 0,
            "cuisine": 1,
            "title": 1,
            "rating": 1,
            "prep_time": 1,
            "cook_time": 1,
            "total_time": 1,
            "description": 1,
            "nutrients": 1,
            "serves": 1
        }
    })
    return list(collection.aggregate(pipeline))