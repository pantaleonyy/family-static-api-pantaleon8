"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify, url_for
from flask_cors import CORS
from utils import APIException, generate_sitemap
from datastructures import FamilyStructure

app = Flask(__name__)
app.url_map.strict_slashes = False
CORS(app)

# Create the jackson family object
jackson_family = FamilyStructure("Jackson")


# Handle/serialize errors like a JSON object
@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code


# Generate sitemap with all your endpoints
@app.route('/')
def sitemap():
    return generate_sitemap(app)


@app.route('/members', methods=['GET'])
def handle_hello():
    members = jackson_family.get_all_members()
    response_body = {
        "hello": "world",
        "family": members
    }
    return jsonify(response_body), 200


# 🔥 NUEVOS ENDPOINTS

@app.route('/member/<int:id>', methods=['GET'])
def get_single_member(id):
    member = jackson_family.get_member(id)

    if member is None:
        return jsonify({"msg": "Member not found"}), 404

    return jsonify(member), 200


@app.route('/member', methods=['POST'])
def add_new_member():
    body = request.get_json()

    if body is None:
        return jsonify({"msg": "You must send a request body"}), 400

    new_member = jackson_family.add_member(body)
    return jsonify(new_member), 200


@app.route('/member/<int:id>', methods=['DELETE'])
def delete_single_member(id):
    deleted = jackson_family.delete_member(id)

    if deleted is False:
        return jsonify({"msg": "Member not found"}), 404

    return jsonify({"done": True}), 200


# This only runs if `$ python src/app.py` is executed
if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)