import traceback
from sqlalchemy import text, create_engine
from sqlalchemy.orm import sessionmaker

# Use a fresh in-memory engine to isolate any DB file locking
engine = create_engine("sqlite:///./gym_test.db", connect_args={"check_same_thread": False})

try:
    from app.db.database import Base
    from app.models.user import User
    from app.models.role import Role, RolePermission

    Base.metadata.create_all(bind=engine)
    print("Tables created in fresh test DB")

    Session = sessionmaker(bind=engine)
    db = Session()

    # Raw SQL test
    r = db.execute(text("SELECT COUNT(*) FROM users"))
    print("Raw SQL user count:", r.scalar())

    # ORM query
    from app.core.security import get_password_hash
    new_user = User(
        email="debug@test.com",
        hashed_password=get_password_hash("test123"),
        full_name="Debug User",
        role="admin"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    print(f"User created: {new_user.id}")

    found = db.query(User).filter(User.email == "debug@test.com").first()
    print(f"User ORM query: {found.email if found else None}")

    db.close()

except Exception as e:
    print(f"ERROR: {e}")
    traceback.print_exc()
finally:
    import os; os.remove("gym_test.db") if os.path.exists("gym_test.db") else None
