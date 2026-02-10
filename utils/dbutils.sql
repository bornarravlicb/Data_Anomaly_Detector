CREATE TABLE IF NOT EXISTS data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    row_id INTEGER,
    column_name TEXT,
    value REAL
);

CREATE TABLE IF NOT EXISTS anomalies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    row_id INTEGER,
    column_name TEXT,
    value REAL,
    score REAL
);
