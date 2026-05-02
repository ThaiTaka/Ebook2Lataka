import psycopg2

DB_CONFIG = {
    "user": "postgres",
    "password": "p@ssword1",
    "host": "localhost",
    "port": "5432",
    "database": "postgres",
}

DATABASE_NAME = "ebook2latex_db"


def create_database() -> None:
    connection = None
    cursor = None

    try:
        connection = psycopg2.connect(**DB_CONFIG)
        connection.autocommit = True
        cursor = connection.cursor()
        cursor.execute(f"CREATE DATABASE {DATABASE_NAME};")
        print(f"Tạo database '{DATABASE_NAME}' thành công.")
    except Exception as error:
        print(f"Lỗi khi tạo database: {error}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


if __name__ == "__main__":
    create_database()
