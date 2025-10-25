from app import create_app, db

app = create_app()


@app.route("/")
def hello_world():
    return "Hello, World!"


if __name__ == "__main__":
    with app.app_context():  # ← Flaskアプリのコンテキストを有効化
        db.create_all()
        print("All tables created successfully!")
