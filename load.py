#Load data 

import psycopg2  
from psycopg2 import sql 
from psycopg2 import extras 
from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER, TARGET_TABLE

def load_news(transformed_data):
    conn = psycopg2.connect(
        host = DB_HOST,
        dbname = DB_NAME,
        user = DB_USER,
        password = DB_PASSWORD,
        port = DB_PORT
    )

    cur = conn.cursor()

    try:
        print(f"Successfully connected to database: {DB_NAME} with user: {DB_USER}")

    except psycopg2.Error as e:
        print(f"Check connection details. Error: {e}") 

    create_table = sql.SQL("""
        CREATE TABLE IF NOT EXISTS {table} (
            source VARCHAR(500),
            author VARCHAR(500),
            title VARCHAR(500),
            description VARCHAR(500),
            publishedat TIMESTAMPTZ,
            load_date TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP);
    """).format(table = sql.Identifier(TARGET_TABLE))

    try:
        cur.execute(create_table)
        conn.commit()
        print(f"Successfully created table: {TARGET_TABLE} or already exists")
    
    except psycopg2.Error as e:
        conn.rollback()
        print(f"Check connection details. Error: {e}")

    #transformed_data.columns = transformed_data.columns.str.lower()

    columns_to_load = ['source', 'author', 'title', 'description', 'publishedat']

    values_to_load = [tuple(row) for row in transformed_data.values]

    insert_query = sql.SQL("""
        INSERT INTO {table} ({columns})
        VALUES %s
    """).format(table = sql.Identifier(TARGET_TABLE),
                columns = sql.SQL(', ').join(map(sql.Identifier,columns_to_load)))
    
    try:
        extras.execute_values(cur,insert_query,values_to_load)
        conn.commit() 
        print(f"Successfully loaded {len(values_to_load)} rows into table: {TARGET_TABLE}")

    except psycopg2.Error as e:
        conn.rollback()
        print(f"Check syntax error: {e}")