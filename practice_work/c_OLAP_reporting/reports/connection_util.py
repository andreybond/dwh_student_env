import os
from sqlalchemy import create_engine

ROOT_PATH = '/workspace/practice_work/c_OLAP_reporting/reports'
    
def get_engine():
    # Build a connection string using environment variables
    user = os.getenv('POSTGRES_USER', 'dwh_user')
    password = os.getenv('POSTGRES_PASSWORD', 'dwh_pass')
    host = os.getenv('POSTGRES_HOST', 'pgsql')
    port = os.getenv('POSTGRES_PORT', '5432')
    dbname = os.getenv('OLAP_DB', 'olap_db')
    conn_str = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
    return create_engine(conn_str)