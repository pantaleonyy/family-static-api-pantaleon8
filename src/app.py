"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from utils import APIException, generate_sitemap
from datastructures import FamilyStructure

app = Flask(__name__)
app.url_map.strict_slashes = False
CORS(app)

jackson_family = FamilyStructure("Jackson")


@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code


@app.route('/')
def sitemap():
    return generate_sitemap(app)


# ✅ GET ALL
@app.route('/members', methods=['GET'])
def get_all_members():
    return jsonify(jackson_family.get_all_members()), 200


# ✅ POST (IMPORTANTE: /members)
@app.route('/members', methods=['POST'])
def add_new_member():
    body = request.get_json()

    if body is None:
        return jsonify({"msg": "You must send a request body"}), 400

    if not body.get("first_name") or not body.get("age") or not body.get("lucky_numbers"):
        return jsonify({"msg": "Missing data"}), 400

    new_member = jackson_family.add_member(body)
    return jsonify(new_member), 200


# ✅ GET ONE
@app.route('/members/<int:id>', methods=['GET'])
def get_single_member(id):
    member = jackson_family.get_member(id)

    if member is None:
        return jsonify({"msg": "Member not found"}), 404

    return jsonify(member), 200


# ✅ DELETE
@app.route('/members/<int:id>', methods=['DELETE'])
def delete_single_member(id):
    deleted = jackson_family.delete_member(id)

    if deleted is False:
        return jsonify({"msg": "Member not found"}), 404

    return jsonify({"done": True}), 200


if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)