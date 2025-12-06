from sqlalchemy import text
from db import get_engine

SQL_TRANSFORM_IRIS="""
DELETE FROM iris_clean;

INSERT INTO iris_clean(
    sepal_length,sepal_width,petal_length,petal_width,species_clean,size_label
)
SELECT
sepal_length,sepal_width,petal_length,petal_width,
COALESCE(species,'unknown') AS species_clean,
CASE
    WHEN petal_length < 2 THEN 'small'
    WHEN petal_length < 5 THEN 'medium'
    ELSE 'large'
    END AS size_label
FROM iris_raw;
"""

def run_transform():
    engine=get_engine()
    with engine.connect() as conn:
        conn.execute(text(SQL_TRANSFORM_IRIS))
        conn.commit()
        
    print("[Transform] irish_clean refreshed")
    
if __name__=="__main__":
    run_transform()