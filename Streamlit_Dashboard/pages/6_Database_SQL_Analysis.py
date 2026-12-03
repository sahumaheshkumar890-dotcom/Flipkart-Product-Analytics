
import streamlit as st
import pandas as pd
import sys
from pathlib import Path

st.set_page_config(
    page_title="Database & SQL Analysis",
    page_icon="🗄️",
    layout="wide"
)

# Project folder ko Python path mein add karna
project_folder = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_folder))

from db_connection import get_connection

st.title("🗄️ MySQL Database & SQL Analysis")
st.write("Explore database tables and execute read-only SQL queries.")

# Database connection test
try:
    conn, db_type = get_connection()
    if db_type == "mysql":
    st.success("MySQL Database Connected Successfully!")
    else:
    st.success("Showing data from CSV via SQLite")


    # Show all database tables
    if db_type == "mysql":
    cursor.execute("SHOW TABLES")
    else:
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]

    st.subheader("Database Tables")

    if tables:
        st.write("Available Tables:", ", ".join(tables))

        selected_table = st.selectbox(
            "Select a table to preview",
            tables
        )

        safe_table = selected_table.replace("`", "``")
        cursor.execute(f"SELECT * FROM `{safe_table}` LIMIT 100")

        rows = cursor.fetchall()
        columns = [item[0] for item in cursor.description]

        table_df = pd.DataFrame(rows, columns=columns)

        st.subheader(f"{selected_table} Table Preview")
        st.dataframe(
            table_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"Showing up to 100 rows from {selected_table}.")

    else:
        st.warning("No tables found in this database.")

    st.divider()

    # SQL Query section
    st.subheader("Run SQL Query")

    default_query = "SELECT * FROM products LIMIT 10;"

    sql_query = st.text_area(
        "Enter your SELECT query",
        value=default_query,
        height=120
    )

    if st.button("Execute SQL Query"):
        clean_query = sql_query.strip().rstrip(";").strip()

        if not clean_query:
            st.warning("Please enter a SQL query.")

        elif not clean_query.upper().startswith("SELECT "):
            st.error("Only SELECT queries are allowed.")

        elif ";" in clean_query:
            st.error("Please enter only one SQL query at a time.")

        else:
            try:
                cursor.execute(clean_query)
                result_rows = cursor.fetchall()

                result_columns = [
                    item[0] for item in cursor.description
                ]

                result_df = pd.DataFrame(
                    result_rows,
                    columns=result_columns
                )

                st.success(
                    f"Query executed successfully! "
                    f"{len(result_df)} rows returned."
                )

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

            except Exception as query_error:
                st.error(f"SQL Error: {query_error}")

    cursor.close()
    conn.close()

except Exception as error:
    st.error("MySQL connection failed.")
    st.exception(error)
    st.info(
        "Please check your MySQL service, database name, "
        "username and secrets.toml settings."
    )
