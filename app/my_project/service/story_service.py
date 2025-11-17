from app.my_project.dao.story_dao import StoryDAO

class StoryService:

    def __init__(self):
        self.story_dao = StoryDAO()

    def get_stories_by_author(self, author_id):
        return self.story_dao.find_by_author_id(author_id)

    def get_story_by_id(self, story_id):
        return self.story_dao.find_by_id(story_id)

    def get_stories_by_hashtag_id(self, hashtag_id):
        return self.story_dao.find_stories_by_hashtag_id(hashtag_id)