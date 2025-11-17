from flask import Blueprint, jsonify, request
from app.my_project.service.user_service import UserService
from app.my_project.service.story_service import StoryService

user_routes = Blueprint('user_routes', __name__, url_prefix='/users')
user_service = UserService()
story_service = StoryService()


@user_routes.route('', methods=['GET'])
def get_all_users():
    users = user_service.get_all_users()
    return jsonify(users), 200

@user_routes.route('/<int:user_id>', methods=['GET'])
def get_user_by_id(user_id):
    user = user_service.get_user_by_id(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404

@user_routes.route('', methods=['POST'])
def create_user():
    user_data = request.json
    new_user = user_service.create_user(user_data)
    if new_user:
        return jsonify(new_user), 201
    return jsonify({"error": "Failed to create user"}), 400

@user_routes.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user_data = request.json
    updated_user = user_service.update_user(user_id, user_data)
    if updated_user:
        return jsonify(updated_user), 200
    return jsonify({"error": "User not found or no data changed"}), 404

@user_routes.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    success = user_service.delete_user(user_id)
    if success:
        return jsonify({"message": "User deleted successfully"}), 200
    return jsonify({"error": "User not found"}), 404

@user_routes.route('/<int:user_id>/stories', methods=['GET'])
def get_stories_by_author(user_id):
    user = user_service.get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    stories = story_service.get_stories_by_author(user_id)
    return jsonify(stories), 200