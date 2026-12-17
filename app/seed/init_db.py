from sqlalchemy import inspect, text
from app.config.database import engine


def create_table():
    query1="""
    CREATE TABLE IF NOT EXISTS users(
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50) NOT NULL,
        email VARCHAR(50) NOT NULL,
        age INT,
        role ENUM("admin","employee","shipper") DEFAULT "shipper",
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    query2="""
CREATE TABLE IF NOT EXISTS shipments(
        id INT PRIMARY KEY AUTO_INCREMENT,
        weight DOUBLE NOT NULL,
        status ENUM("pending","delivered","in_transit","cancelled") DEFAULT "pending",
        origin VARCHAR(100) NOT NULL,
        destination VARCHAR(100) NOT NULL,
        user INT,
        CONSTRAINT foreign_user
        FOREIGN KEY (user)
        REFERENCES users(id)
    )"""
    with engine.begin() as conn:
        conn.execute(text(query1))
        user_columns = {
            column["name"] for column in inspect(conn).get_columns("users")
        }
        if "role" not in user_columns:
            conn.execute(
                text(
                    "ALTER TABLE users ADD COLUMN role "
                    "ENUM('admin','employee','shipper') NOT NULL DEFAULT 'shipper'"
                )
            )
        conn.execute(text(query2))
    print("Database tables initialized successfully!")