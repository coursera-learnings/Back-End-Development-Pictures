from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    return jsonify(data)

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    for item in data:
        if item["id"] == id:
            return jsonify(item)
    
    return jsonify(error="picture not found"), 404

######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    global data
    payload = request.get_json()
    for item in data:
        if payload["id"] == item["id"]:
            return jsonify(Message=f"picture with id {payload['id']} already present"), 302
    data += [payload]
    return jsonify(payload), 201

######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    global data

    payload = request.get_json()
    for item in data:
        if item["id"] == id:
            for key in item:
                item[key] = payload[key]
            return jsonify(item)
    return jsonify(message="picture not found"), 404

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    global data
    new_data = [item for item in data if item["id"] != id]
    if len(new_data) == len(data):
        return jsonify(message="picture not found"), 404
    data = new_data
    return make_response(('', 204))
