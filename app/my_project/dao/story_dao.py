import mysql.connector
from flask import current_app

class StoryDAO:

    def get_db_connection(self):
        config = current_app.config['mysql']
        try:
            conn = mysql.connector.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                database=config['database'],
                port=config['port']
            )
            return conn
        except mysql.connector.Error as err:
            print(f"Помилка з'єднання з БД: {err}")
            return None

    def find_by_author_id(self, author_id):
        conn = self.get_db_connection()
        if not conn:
            return []
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM stories WHERE author_id = %s", (author_id,))
            stories = cursor.fetchall()
            return stories
        except mysql.connector.Error as err:
            print(f"Помилка SQL-запиту: {err}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def find_by_id(self, story_id):
        conn = self.get_db_connection()
        if not conn:
            return None
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM stories WHERE id = %s", (story_id,))
            story = cursor.fetchone()
            return story
        except mysql.connector.Error as err:
            print(f"Помилка SQL-запиту: {err}")
            return None
        finally:
            cursor.close()
            conn.close()

    def find_stories_by_hashtag_id(self, hashtag_id):
        conn = self.get_db_connection()
        if not conn:
            return []
        cursor = conn.cursor(dictionary=True)
        
        query = """
        SELECT s.* FROM stories s
        JOIN story_hashtags sh ON s.id = sh.story_id
        WHERE sh.hashtag_id = %s
        """
        
        try:
            cursor.execute(query, (hashtag_id,))
            stories = cursor.fetchall()
            return stories
        except mysql.connector.Error as err:
            print(f"Помилка SQL-запиту: {err}")
            return []
        finally:
            cursor.close()
            conn.close()