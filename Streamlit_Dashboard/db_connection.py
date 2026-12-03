
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

def get_connection():
    
    try:
        import mysql.connector
        cfg = st.secrets["mysql"]
        conn = mysql.connector.connect(
            host=cfg["host"],
            user=cfg["user"],
            password=cfg["password"],
            database=cfg["database"],
            port=int(cfg.get("port", 3306))
        )
        return conn, "mysql"
    except Exception:
        pass

    # 2. Cloud Don't search MySQL, CSV to make SQLite 
        base_folder = Path(__file__).resolve().parents[1]
    csv_files = list(base_folder.rglob("*.csv")) + list(base_folder.rglob("*.CSV"))
    csv_files = [p for p in csv_files if ".git" not in str(p)]
    # sabse bada csv hi main data hai
    csv_file = max(csv_files, key=lambda p: p.stat().st_size)
    df = pd.read_csv(csv_file)
    # column name saaf karo taaki SQL chale
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]

    conn = sqlite3.connect(":memory:", check_same_thread=False)
    df.to_sql("products", conn, index=False, if_exists="replace")
    return conn, "sqlite"
