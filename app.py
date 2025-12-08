import yaml
from flask import Flask, jsonify
from flask_mysqldb import MySQL

from app.my_project.controller.user_controller import user_routes
from app.my_project.controller.story_controller import story_routes
from app.my_project.controller.hashtag_controller import hashtag_routes

app = Flask(__name__)

mysql = MySQL(app)

try:
    with open('app/config/app.yml', 'r') as f:
        config = yaml.safe_load(f)
        app.config['mysql'] = config['mysql']

        db_conf = config['mysql']
        app.config['MYSQL_HOST'] = db_conf.get('host', 'localhost')
        app.config['MYSQL_USER'] = db_conf.get('user', 'root')
        app.config['MYSQL_PASSWORD'] = db_conf.get('password', '')
        app.config['MYSQL_DB'] = db_conf.get('db', 'instagram3')
        
        print("Конфігурацію MySQL завантажено.")

except Exception as e:
    print(f"Помилка завантаження app.yml: {e}")
    exit(1)

app.register_blueprint(user_routes)
app.register_blueprint(story_routes)
app.register_blueprint(hashtag_routes)

@app.route('/')
def hello():
    return "Привіт! Мій API для Instagram 3 працює!"

@app.route('/users/stats', methods=['GET'])
def get_user_stats():
    cur = mysql.connection.cursor()
    cur.callproc('get_user_stats_proc')
    rv = cur.fetchall()
    cur.close()
    return jsonify(rv)

@app.route('/users/cursor/split', methods=['GET'])
def cursor_split_tables():
    cur = mysql.connection.cursor()
    cur.callproc('sp_cursor_split_tables')
    rv = cur.fetchall()
    while cur.nextset():
        pass
    mysql.connection.commit()
    cur.close()
    return jsonify(rv)

@app.route('/users/cursor/random-split', methods=['GET'])
def random_split_users():
    cur = mysql.connection.cursor()
    cur.callproc('sp_split_users_randomly')
    rv = cur.fetchall()
    while cur.nextset():
        pass
    mysql.connection.commit()
    cur.close()
    return jsonify(rv)

@app.route('/trigger/log_delete', methods=['GET'])
def test_log_delete():
    try:
        cur = mysql.connection.cursor()
        cur.execute("DELETE FROM users ORDER BY id DESC LIMIT 1")
        mysql.connection.commit()
        
        cur.execute("SELECT * FROM user_deletion_logs ORDER BY log_id DESC LIMIT 5")
        rv = cur.fetchall()
        cur.close()
        return jsonify(rv)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/trigger/bad_insert', methods=['GET'])
def test_bad_insert():
    try:
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO dummy_data (label) VALUES ('Test00')")
        mysql.connection.commit()
        return jsonify({'message': 'Inserted successfully (Trigger Failed)'})
    except Exception as e:
        return jsonify({'expected_error': str(e)})

@app.route('/trigger/prevent_delete', methods=['GET'])
def test_prevent_delete():
    try:
        cur = mysql.connection.cursor()
        cur.execute("DELETE FROM genres LIMIT 1")
        mysql.connection.commit()
        return jsonify({'message': 'Deleted successfully (Trigger Failed)'})
    except Exception as e:
        return jsonify({'expected_error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)