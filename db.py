import os
from sqlalchemy import create_engine,text
from sqlalchemy.engine import Engine
from dotenv import load_dotenv
from pathlib import Path

def load_env():    #this function is used to load variables from .env
    project_root = Path(__file__).resolve().parents[1]
    env_path = project_root / ".env"
    load_dotenv(env_path)

def get_engine() -> Engine:
    load_env()
    db_user=os.environ["DB_USER"]
    db_password=os.environ["DB_PASSWORD"]
    db_host=os.environ.get("DB_HOST","localhost")
    db_port=os.environ.get("DB_PORT","5433")
    db_name=os.environ["DB_NAME"]
    
    # SQLAlchemy URL with psycopg2 driver
    
    db_url=(
        f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    )
    
    return create_engine(db_url,echo=False,future=True)

if __name__ =="__main__":
    engine=get_engine()
    with engine.connect() as conn:
        res=conn.execute(text("SELECT 1;"))
        print("DB connection:",res.scalar())