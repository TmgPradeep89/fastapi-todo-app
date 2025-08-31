from app.db.base import Base
from app.db.session import engine
from app.models.user import User  # import all your models here

# Create all tables
Base.metadata.create_all(bind=engine)

print("Tables created successfully!")
