from sqlalchemy import text
from db import get_engine

# define the table using pure sql query ddl
DDL_IRIS_RAW="""
CREATE TABLE IF NOT EXISTS iris_raw(
    id SERIAL PRIMARY KEY,
    sepal_length FLOAT,
    sepal_width FLOAT,
    petal_length FLOAT,
    petal_width FLOAT,
    species VARCHAR(50),
    loaded_at TIMESTAMPTZ DEFAULT NOW()
);
"""

DDL_IRIS_CLEAN="""
CREATE TABLE IF NOT EXISTS iris_clean(
    id SERIAL PRIMARY KEY,
    sepal_length FLOAT,
    sepal_width FLOAT,
    petal_length FLOAT,
    petal_width FLOAT,
    species_clean VARCHAR(50),
    size_label VARCHAR(50),
    cleaned_at TIMESTAMPTZ DEFAULT NOW()
);
"""

def create_raw_table():
    """
    connect to postgres and create iris_raw table if it doesnot exists
    """
    engine=get_engine()
    with engine.connect() as conn:
        conn.execute(text(DDL_IRIS_RAW))
        conn.commit()

def create_clean_table():
    engine=get_engine()
    with engine.connect() as conn:
        conn.execute(text(DDL_IRIS_CLEAN))
        conn.commit()    
        
if __name__=="__main__":
    create_raw_table()
    create_clean_table()
    print("iris_raw and iris_clean table created if it did not exists")
    