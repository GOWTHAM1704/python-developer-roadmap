from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Setup
Base = declarative_base()
engine = create_engine('sqlite:///users.db')
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password = Column(String) # In a real app, use hashing (e.g. bcrypt)!

    def __repr__(self):
        return f"<User(username='{self.username}')>"

# Create table
Base.metadata.create_all(engine)

def register_user(username, password):
    new_user = User(username=username, password=password)
    session.add(new_user)
    try:
        session.commit()
        print(f"✅ User '{username}' registered successfully!")
    except Exception as e:
        session.rollback()
        print(f"❌ Error: Username might already exist.")

def main():
    print("--- 🔐 SQLAlchemy User Auth ---")
    u = input("Username: ")
    p = input("Password: ")
    register_user(u, p)
    
    # Show all users
    users = session.query(User).all()
    print("\nAll Users in DB:")
    for user in users:
        print(user)

if __name__ == "__main__":
    main()
