import mysql.connector
from flask import current_app

class UserDAO:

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
            print(f"{err}")
            return None

    def find_all(self):
        conn = self.get_db_connection()
        if not conn:
            return []
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()
            return users
        except mysql.connector.Error as err:
            print(f"{err}")
            return []
        finally:
            cursor.close()
            conn.close()

    def find_by_id(self, user_id):
        conn = self.get_db_connection()
        if not conn:
            return None
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
            return user
        except mysql.connector.Error as err:
            print(f"{err}")
            return None
        finally:
            cursor.close()
            conn.close()

    def create(self, user_data):
        conn = self.get_db_connection()
        if not conn:
            return None
        cursor = conn.cursor()
        try:
            query = """
            INSERT INTO users (username, full_name, email) 
            VALUES (%s, %s, %s)
            """
            cursor.execute(query, (
                user_data['username'], 
                user_data['full_name'], 
                user_data['email']
            ))
            conn.commit()
            return cursor.lastrowid
        except mysql.connector.Error as err:
            print(f"{err}")
            conn.rollback()
            return None
        finally:
            cursor.close()
            conn.close()

    def update(self, user_id, user_data):
        conn = self.get_db_connection()
        if not conn:
            return 0
        cursor = conn.cursor()
        try:
            query = """
            UPDATE users SET 
            username = %s, 
            full_name = %s, 
            email = %s 
            WHERE id = %s
            """
            cursor.execute(query, (
                user_data['username'], 
                user_data['full_name'], 
                user_data['email'],
                user_id
            ))
            conn.commit()
            return cursor.rowcount
        except mysql.connector.Error as err:
            print(f"{err}")
            conn.rollback()
            return 0
        finally:
            cursor.close()
            conn.close()

    def delete(self, user_id):
        conn = self.get_db_connection()
        if not conn:
            return 0
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
            conn.commit()
            return cursor.rowcount
        except mysql.connector.Error as err:
            print(f"{err}")
            conn.rollback()
            return 0
        finally:
            cursor.close()
            conn.close()

    def call_add_user_warning(self, user_id, warning_text):
        conn = self.get_db_connection()
        if not conn:
            return False
        cursor = conn.cursor()
        try:
            cursor.callproc('sp_add_user_warning', (user_id, warning_text))
            conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"{err}")
            conn.rollback()
            return False
        finally:
            cursor.close()
            conn.close()

    def call_follow_user(self, follower_username, followee_username):
        conn = self.get_db_connection()
        if not conn:
            return False
        cursor = conn.cursor()
        try:
            cursor.callproc('sp_follow_by_username', (follower_username, followee_username))
            conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"{err}")
            conn.rollback()
            return False
        finally:
            cursor.close()
            conn.close()

    def call_insert_10_nonames(self):
        conn = self.get_db_connection()
        if not conn:
            return False
        cursor = conn.cursor()
        try:
            cursor.callproc('sp_insert_nonames')
            conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"{err}")
            return False
        finally:
            cursor.close()
            conn.close()