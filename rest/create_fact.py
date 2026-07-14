# TASKS P1.2, P4.5

from flask import render_template, request
from database import create_fact

def create_route():
    if request.method == "GET":
        # TODO: (Task P1.2) Render the create.html template
        render_template("templates/create.html")

    if request.method == "POST":
        # TODO: (Task P1.2) Get the fact_text from the form
        fact_text = request.form.get("fact_text")


        # TODO: (Task P4.5) Get the category from the form

        # TODO: (Task P1.2) Check that fact text is provided, if not return an error
        if not fact_text:
            return "fact_text not found", 400

        # TODO: (Task P1.2) Call the create_fact function from the database folder
        created_fact = create_fact(fact_text)
        # TODO: (Task P4.5) Pass the category to the create_fact function

        return render_template("templates/create.html", random_fact=created_fact.fact) # TODO: (Task P1.2) Pass the HTML template, fact and category (Task P4.5) parameters
