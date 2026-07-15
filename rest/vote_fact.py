# Task P3.2

# TODO: Import necessary modules
from flask import jsonify, request
from database import vote_fact

def vote_route():
    data = request.json
    # TODO: Extract fact_id from the JSON data
    fact_id = data.get("fact_id")
    # TODO: Extract vote_type from the JSON data
    vote_type = data.get("vote_type")

    try:
        fact_details = vote_fact(fact_id, vote_type)# TODO: Call the vote_fact function to get the updated fact details after voting

        if vote_type == "likes":
            new_count = fact_details.likes # TODO: Determine the new count based on the vote type
        else:
            new_count = fact_details.dislikes

        response = {"fact_id" : fact_id,
                    "new_count" : new_count,
                    "likes" : fact_details.likes,
                    "dislikes" : fact_details.dislikes,
                    }

        # TODO: Create the response JSON with fact_id, new_count, likes, and dislikes
        
        return jsonify(response), 200 # Return the JSON response with status code 200 for successful vote
    except ValueError as e: # Catch the ValueError raised by vote_fact for invalid vote types
        return jsonify({"error": str(e)}), 400