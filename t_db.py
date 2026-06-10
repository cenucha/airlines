from database import create_connection

conn = create_connection()
if conn:
    cursor = conn.cursor()
    cursor.execute("SELECT fname, name FROM passenger WHERE passport_passenger = %s", ("4432123457",))
    result = cursor.fetchone()
    print(f"Результат: {result}")
    cursor.close()
    conn.close()
else:
    print("Подключение не установлено")