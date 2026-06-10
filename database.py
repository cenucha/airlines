import pymysql

def create_connection():
    try:
        connection = pymysql.connect(
            host="127.0.1.27",
            port=3306,
            user="root",
            password="",
            database="airlines",
        )
        print("1. Соединение с БД успешно")
        return connection
    except Exception as e:
        print(f"1. Ошибка подключения: {e}")
        return None

