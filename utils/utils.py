import pandas as pd
import sqlite3

def init_db(db_path='data.db', sql_path='utils/dbutils.sql'):
    conn = sqlite3.connect(db_path)
    with open(sql_path, 'r') as f:
        conn.executescript(f.read())
    conn.close()

def load_csv_to_sqlite(file_path, db_path='data.db'):
    df = pd.read_csv(file_path)
    df_long = df.reset_index().melt(id_vars=['index'], var_name='column_name', value_name='value')
    df_long.rename(columns={'index': 'row_id'}, inplace=True)
    conn = sqlite3.connect(db_path)
    df_long.to_sql('data', conn, if_exists='replace', index=False)
    conn.close()

def save_anomalies_to_sqlite(anomaly_csv, db_path='data.db'):
    df = pd.read_csv(anomaly_csv)
    if 'score' not in df.columns:
        df['score'] = None
    conn = sqlite3.connect(db_path)
    df.to_sql('anomalies', conn, if_exists='replace', index=False)
    conn.close()

def query_anomalies(db_path='data.db'):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql('SELECT * FROM anomalies', conn)
    conn.close()
    return df
