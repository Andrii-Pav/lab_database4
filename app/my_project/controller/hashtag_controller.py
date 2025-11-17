from flask import Blueprint, jsonify
from app.my_project.service.story_service import StoryService
from app.my_project.service.hashtag_service import HashtagService

hashtag_routes = Blueprint('hashtag_routes', __name__, url_prefix='/hashtags')
story_service = StoryService()
hashtag_service = HashtagService()

@hashtag_routes.route('/<int:hashtag_id>/stories', methods=['GET'])
def get_stories_for_hashtag(hashtag_id):
    hashtag = hashtag_service.get_hashtag_by_id(hashtag_id)
    if not hashtag:
        return jsonify({"error": "Hashtag not found"}), 404
    
    stories = story_service.get_stories_by_hashtag_id(hashtag_id)
    
    return jsonify({"hashtag": hashtag, "stories": stories}), 200


@hashtag_routes.route('/all-with-stories', methods=['GET'])
def get_all_hashtags_with_stories():
    all_data = hashtag_service.get_all_hashtags_with_stories()
    return jsonify(all_data), 200