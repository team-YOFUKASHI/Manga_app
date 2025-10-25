from app import db
from sqlalchemy import func


class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True), server_default=func.now()
    )  # 新規追加時にDBが自動で現在時刻を設定
    updated_at = db.Column(
        db.DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )  # 新規追加時+更新時に自動で現在時刻を設定

    # Comicモデルとの関係を定義（1対多）
    # user.comics で「ユーザーの漫画一覧」を取得
    # comic.user で「その漫画を登録したユーザー」を取得できる
    comics = db.relationship("Comic", backref="user", lazy="select")

    def __repr__(self):
        return f"User {self.id}, {self.name}"  # デバッグ表示用


class Comic(db.Model):

    __tablename__ = "comics"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    app_name = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    update_weekday = db.Column(db.String(10))
    created_at = db.Column(db.DateTime(timezone=True), server_default=func.now())
    updated_at = db.Column(
        db.DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    def __repr__(self):
        return f"Comic {self.id}, {self.app_name}, {self.title}"
