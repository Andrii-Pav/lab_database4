import yaml
from flask import Flask

from app.my_project.controller.user_controller import user_routes
from app.my_project.controller.story_controller import story_routes
from app.my_project.controller.hashtag_controller import hashtag_routes

app = Flask(__name__)

try:
    with open('app/config/app.yml', 'r') as f:
        config = yaml.safe_load(f)
        app.config['mysql'] = config['mysql']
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

if __name__ == '__main__':
    app.run(debug=True, port=5000)