from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/expense_menagement"
DATABASE_URL = "postgresql+psycopg2://student_management_system_j30w_user:aXEMN4DKWUuQ7U6PICxop7OyV0fBym3E@dpg-dcce236q1p3s73fs7ba0-a.oregon-postgres.render.com/student_management_system_j30w"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(autocommit = False, autoflush = False,bind=engine)
Base = declarative_base()


