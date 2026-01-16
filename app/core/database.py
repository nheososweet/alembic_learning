import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# 1. Load environment variables from .env file
load_dotenv()

# 2. Get the database URL
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")
if not SQLALCHEMY_DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in .env file")

# 3. Create the SQLAlchemy engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 4. Create a SessionLocal class
# Each request will need a separate session to work with.
# autocommit=False: To avoid accidentally saving incorrect data. We will commit manually.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 5. Create a Base class
# All models will inherit from this Base class.
Base = declarative_base()
