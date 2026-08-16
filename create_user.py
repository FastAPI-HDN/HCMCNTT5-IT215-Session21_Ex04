from app.database import SessionLocal, Base, engine
from app.models import User
from app.security import hash_password


Base.metadata.create_all(bind=engine)


db = SessionLocal()


email = "admin@gmail.com"
password = "12345678"


# Kiểm tra user đã tồn tại chưa
existing_user = (
    db.query(User)
    .filter(User.email == email)
    .first()
)

if existing_user:
    print("User đã tồn tại")

else:

    hashed_password = hash_password(password)

    user = User(
        email=email,
        password=hashed_password,
        role="admin",
        is_active=True
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    print("Tạo user thành công")
    print("Email:", email)
    print("Password:", password)


db.close()