from app.db.session import engine, SessionLocal
from app.db.models import Base, User, Product
from app.core.security import get_password_hash

def seed_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Check if admin exists
    admin = db.query(User).filter(User.email == "admin@secureshop.com").first()
    if not admin:
        admin = User(
            email="admin@secureshop.com",
            hashed_password=get_password_hash("admin"),
            full_name="Admin User",
            is_superuser=True
        )
        db.add(admin)
        
    # Check if products exist
    products = db.query(Product).all()
    if not products:
        sample_products = [
            Product(name="Premium Wireless Headphones", description="High-quality noise-canceling headphones.", price=299.99, stock=50, category="Electronics"),
            Product(name="Mechanical Keyboard", description="RGB mechanical keyboard.", price=149.99, stock=30, category="Electronics"),
            Product(name="Smart Watch Series X", description="Advanced health tracking.", price=399.99, stock=20, category="Wearables"),
        ]
        db.add_all(sample_products)
        
    db.commit()
    db.close()
    print("Database seeded!")

if __name__ == "__main__":
    seed_db()
