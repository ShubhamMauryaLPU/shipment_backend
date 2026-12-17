CREATE TABLE users(
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(50) NOT NULL,
    age INT,
    role ENUM("admin","employee","shipper") DEFAULT "shipper"
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)


CREATE TABLE shipments(
    id INT PRIMARY KEY AUTO_INCREMENT,
    weight INT DOUBLE,
    status ENUM("pending","delivered","in_transit","cancelled") DEFAULT "pending",
    origin VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL
    user INT,
    CONSTRAINT foreign_user
    FOREIGN KEY (user)
    REFERENCES users(id)
)
INSERT INTO users 
(name email age role)
VALUES
("shubham","shubham@gamil.com",25,"admin")