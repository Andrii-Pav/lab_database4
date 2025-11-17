from flask import Blueprint, jsonify
from app.my_project.service.story_service import StoryService
from app.my_project.service.hashtag_service import HashtagService

story_routes = Blueprint('story_routes', __name__, url_prefix='/stories')
story_service = StoryService()
hashtag_service = HashtagService()

@story_routes.route('/<int:story_id>/hashtags', methods=['GET'])
def get_hashtags_for_story(story_id):
    story = story_service.get_story_by_id(story_id)
    if not story:
        return jsonify({"error": "Story not found"}), 404
    
    hashtags = hashtag_service.get_hashtags_by_story_id(story_id)
    
    return jsonify({"story": story, "hashtags": hashtags}), 200