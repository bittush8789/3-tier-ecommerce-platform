-- database/init.sql
CREATE DATABASE ecommerce_db;
\c ecommerce_db;

-- We rely on Alembic to manage schemas in a real prod environment
-- This is just for initial setup or testing if Alembic is bypassed

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    is_superuser BOOLEAN DEFAULT FALSE
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    stock INTEGER DEFAULT 0,
    category VARCHAR(100),
    image_url VARCHAR(255)
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    price_at_time DECIMAL(10, 2) NOT NULL
);

-- Insert admin user (password: admin)
INSERT INTO users (email, hashed_password, full_name, is_superuser) 
VALUES ('admin@secureshop.com', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'Admin User', TRUE);

-- Seed some products
INSERT INTO products (name, description, price, stock, category) VALUES
('Premium Wireless Headphones', 'High-quality noise-canceling headphones with 30-hour battery life.', 299.99, 50, 'Electronics'),
('Mechanical Gaming Keyboard', 'RGB mechanical keyboard with tactile switches and macro keys.', 149.99, 30, 'Electronics'),
('Smart Watch Series X', 'Advanced health tracking, ECG, and notifications on your wrist.', 399.99, 20, 'Wearables'),
('Ergonomic Office Chair', 'Comfortable chair designed for long working hours with lumbar support.', 199.99, 15, 'Furniture');
