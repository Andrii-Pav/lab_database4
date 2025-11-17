import json 
from app.my_project.dao.hashtag_dao import HashtagDAO

class HashtagService:

    def __init__(self):
        self.hashtag_dao = HashtagDAO()

    def get_hashtags_by_story_id(self, story_id):
        return self.hashtag_dao.find_hashtags_by_story_id(story_id)

    def get_hashtag_by_id(self, hashtag_id):
        return self.hashtag_dao.find_by_id(hashtag_id)


    def get_all_hashtags_with_stories(self):
        results = self.hashtag_dao.find_all_with_stories()
        for item in results:
            if isinstance(item['stories'], str):
                item['stories'] = json.loads(item['stories'])
        return results