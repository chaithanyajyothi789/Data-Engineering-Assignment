from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///movies.db")

with open("schema.sql") as f:
    schema = f.read()

with engine.begin() as conn:
    conn.execute(text(schema))

print("Database schema created successfully!")
