import mysql.connector
from flask import current_app

class HashtagDAO:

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

    def find_hashtags_by_story_id(self, story_id):
        conn = self.get_db_connection()
        if not conn:
            return []
        cursor = conn.cursor(dictionary=True)
        
        query = """
        SELECT h.id, h.tag 
        FROM hashtags h
        JOIN story_hashtags sh ON h.id = sh.hashtag_id
        WHERE sh.story_id = %s
        """
        
        try:
            cursor.execute(query, (story_id,))
            hashtags = cursor.fetchall()
            return hashtags
        except mysql.connector.Error as err:
            print(f"Помилка SQL-запиту: {err}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def find_by_id(self, hashtag_id):
        conn = self.get_db_connection()
        if not conn:
            return None
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM hashtags WHERE id = %s", (hashtag_id,))
            hashtag = cursor.fetchone()
            return hashtag
        except mysql.connector.Error as err:
            print(f"Помилка SQL-запиту: {err}")
            return None
        finally:
            cursor.close()
            conn.close()

    
    def find_all_with_stories(self):
        conn = self.get_db_connection()
        if not conn:
            return []
        cursor = conn.cursor(dictionary=True)
        
        query = """
        SELECT 
            h.id, 
            h.tag,
            IF(COUNT(s.id) = 0,
               JSON_ARRAY(),
               JSON_ARRAYAGG(
                   JSON_OBJECT(
                       'id', s.id, 
                       'caption', s.caption, 
                       'author_id', s.author_id,
                       'created_at', s.created_at
                   )
               )
            ) as stories
        FROM hashtags h
        LEFT JOIN story_hashtags sh ON h.id = sh.hashtag_id
        LEFT JOIN stories s ON sh.story_id = s.id
        GROUP BY h.id
        ORDER BY h.id
        """
        
        try:
            cursor.execute(query)
            results = cursor.fetchall()
            return results
        except mysql.connector.Error as err:
            print(f"Помилка SQL-запиту: {err}")
            return []
        finally:
            cursor.close()
            conn.close()