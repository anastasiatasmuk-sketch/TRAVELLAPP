from bson.objectid import ObjectId



@admin.route("/places", methods=["GET", "POST"])
def places_panel():

    if request.method == "POST":
        mongo.db.places.insert_one({
            "name": request.form["name"],
            "country": request.form["country"],
            "type": request.form["type"],
            "season": request.form["season"],
            "budget_min": int(request.form["budget_min"]),
            "budget_max": int(request.form["budget_max"]),
            "duration_days": int(request.form["duration_days"]),
            "person": int(request.form["person"]),
            "family_friendly": "family_friendly" in request.form,
            "rating": float(request.form["rating"])
        })

        return redirect(url_for("admin.places_panel"))

    places = mongo.db.places.find()
    return render_template("admin_places.html", places=places)


@admin.route("/update_place/<place_id>", methods=["POST"])
def update_place(place_id):

    mongo.db.places.update_one(
        {"_id": ObjectId(place_id)},
        {"$set": {
            "name": request.form["name"],
            "country": request.form["country"],
            "type": request.form["type"],
            "season": request.form["season"],
            "budget_min": int(request.form["budget_min"]),
            "budget_max": int(request.form["budget_max"]),
            "duration_days": int(request.form["duration_days"]),
            "person": int(request.form["person"]),
            "family_friendly": "family_friendly" in request.form,
            "rating": float(request.form["rating"])
        }}
    )

    return redirect(url_for("admin.places_panel"))


@admin.route("/delete_place/<place_id>", methods=["POST"])
def delete_place(place_id):

    mongo.db.places.delete_one({"_id": ObjectId(place_id)})

    return redirect(url_for("admin.places_panel"))