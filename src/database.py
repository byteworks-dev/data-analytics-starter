def execute_sql_file(cursor, file_path, fetch_all=True):
    with open(file_path, "r") as file:
        sql_script = file.read()

    cursor.execute(sql_script)

    if fetch_all:
        return cursor.fetchall()
    else:
        return cursor.fetchone()