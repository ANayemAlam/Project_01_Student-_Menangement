from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/library_management_system"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base()

