# check_db.py
from app.db.session import engine
from sqlalchemy import inspect

inspector = inspect(engine)

print("Tables in database:", inspector.get_table_names())

for table in inspector.get_table_names():
    print(f"\nSchema for {table}:")
    for column in inspector.get_columns(table):
        print(f" - {column['name']} ({column['type']})")
