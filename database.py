from sqlalchemy.orm import sessionmaker


db_url = "postgresql://username:password@localhost:5432/db_name"
engine = declerative_engine()
sessionLocal = sessionmaker(autocommit = False, autoflush= False, bind = engine)
