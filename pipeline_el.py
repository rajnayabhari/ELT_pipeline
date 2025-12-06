import pandas as pd
from pathlib import Path
from db import get_engine
from schema import create_raw_table

def extract_csv(csv_path:str) -> pd.DataFrame:
    path=Path(csv_path)
    # to make sure file exists
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found in {csv_path}")
    
    # use pandas to load csv
    df=pd.read_csv(csv_path)
    
    # printing info to verify if it exists
    print(f"[EXTRACT] Loaded {len(df)} rows from {csv_path}")
    print("[EXTRACT] Columns:",list(df.columns))
    print("[EXTRACT] Previews:")
    print(df.head())
    return df

def load_to_postgres(df:pd.DataFrame,table_name:str="iris_raw"):
    engine=get_engine()
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",  #append to existing table and not to override it
        index=False,  #this helps to not to write dataframe index as column
        
    )
    print(f"[Load] loaded {len(df)} rows into table '{table_name}'")
    
    
def run_el_pipeline():
    create_raw_table()   #make sure the  raw table exists
    
    csv_path="../data/iris.csv"
    df=extract_csv(csv_path)
    
    load_to_postgres(df)  #this function loads df into postgres
    
if __name__=="__main__":
    run_el_pipeline()