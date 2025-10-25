## 使用技術

| カテゴリ             | 内容                                 |
| -------------------- | ------------------------------------ |
| 言語                 | Python 3.13 / JavaScript             |
| フレームワーク       | Flask 3.1.2                          |
| ORM                  | SQLAlchemy                           |
| データベース         | MySQL                                |
| テンプレートエンジン | Jinja2 　                            |
| フロントエンド       | HTML / CSS / JavaScript（バニラ JS） |
| その他               | Git                                  |

## 目的

- バックエンド開発の練習
- 認証機能の実装
- 基礎的な JS を使う
- JOIN を使った SQL 文の構築

## 機能概要

| 機能       | 内容                                                           |
| ---------- | -------------------------------------------------------------- |
| 認証機能   | ユーザー登録・ログイン・ログアウト                             |
| マンガ登録 | 漫画タイトル、アプリ名、更新曜日の登録                         |
| 更新表示   | 表示した日時に合わせて、更新対象の漫画アプリ名とタイトルを表示 |
| 登録解除   | 登録済みの漫画を削除                                           |

## 開発環境のセットアップ

**仮想環境の作成と有効化**

```bash
python3 -m venv venv
source venv/bin/activate
```

**依存パッケージのインストール**

```bash
pip install -r requirements.txt
```

**MySQL のインストールと実行**

```bash
brew install mysql
brew services start mysql
```

**MySQL データベース作成**

```bash
mysql -u root
```

```bash
CREATE DATABASE manga_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
SHOW DATABASES;
EXIT;
```

**Flask アプリの起動とテーブル作成・確認**

```bash
python3 -m app.manga_app
```

```bash
mysql -u root
```

```bash
USE manga_db;
SHOW TABLES;
```

## 開発サーバーの起動

**通常モード：**

```bash
python -m flask --app app.manga_app run
```

**デバッグモード：**

```bash
python -m flask --app app.manga_app --debug run
```

## ディレクトリ構成

```plaintext
Manga/
├── app/
│   ├── __init__.py      ← Flaskアプリ・DB定義・create_app関数
│   ├── manga_app.py     ← 実行エントリーポイント
│   ├── models.py        ← テーブル定義
│   └── templates/
│       └── home.html
├── .gitignore
├── requirements.txt
└── README.md

```
