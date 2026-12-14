import streamlit as st
import pandas as pd
import numpy as np

st.markdown(
    "<h1 style='color: pink;'>Hello world:</h1> <h2 style='color: #F3E7A8;'>This is my streamlit app:</h2> <h3 style='color: skyblue;'>Miss Phinyanat Saivaw ID:683020056-5</h3>",
    unsafe_allow_html=True
)

from pathlib import Path

import duckdb


database_path = Path(__file__).resolve().parent / "northwind_dw.duckdb"
schemas = {
    "raw": ("raw",),
    "staging": ("staging", "main_staging"),
    "warehouse": ("warehouse", "main_warehouse"),
}

st.set_page_config(page_title="คลังข้อมูล Northwind", layout="wide")
st.title("คลังข้อมูล Northwind")
st.subheader("ตารางในคลังข้อมูล")
st.caption("ข้อมูลรายการตาราง จำนวนแถว และจำนวนคอลัมน์จาก information_schema")

if not database_path.exists():
    st.error(f"ไม่พบไฟล์ฐานข้อมูล: {database_path}")
    st.stop()

connection = duckdb.connect(str(database_path), read_only=True)
try:
    table_metadata = connection.execute(
        """
        select table_schema, table_name, table_type
        from information_schema.tables
        where table_schema in (
            'raw', 'staging', 'warehouse', 'main_staging', 'main_warehouse'
        )
        order by table_schema, table_name
        """
    ).fetchall()

    table_rows = []
    for actual_schema, table_name, table_type in table_metadata:
        schema_name = next(
            name for name, actual_names in schemas.items()
            if actual_schema in actual_names
        )
        quoted_schema = '"' + actual_schema.replace('"', '""') + '"'
        quoted_table = '"' + table_name.replace('"', '""') + '"'

        row_count = connection.execute(
            f"select count(*) from {quoted_schema}.{quoted_table}"
        ).fetchone()[0]
        column_count = connection.execute(
            """
            select count(*)
            from information_schema.columns
            where table_schema = ? and table_name = ?
            """,
            [actual_schema, table_name],
        ).fetchone()[0]

        table_rows.append({
            "schema": schema_name,
            "table": table_name,
            "type": table_type,
            "rows": row_count,
            "columns": column_count,
        })
finally:
    connection.close()

tables = pd.DataFrame(
    table_rows,
    columns=["schema", "table", "type", "rows", "columns"],
)

summary_columns = st.columns(3)
for column, schema_name in zip(summary_columns, schemas):
    table_count = int((tables["schema"] == schema_name).sum())
    column.metric(f"schema {schema_name}", f"{table_count} ตาราง")

st.dataframe(tables, hide_index=True, use_container_width=True)