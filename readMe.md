 
first set sql_url in alembic.ini file sqlalchemy.url = sqlite:///./mydb.db
then you set almebic/env.py database.target = Base.metatarget
from src.config.db import Base


alembic current
  alembic/versions/
  alembic stamp head
  alembic revision --autogenerate -m "add userType column"
alembic revision --autogenerate -m "init users table"