CREATE TABLE clients
(
    code SERIAL PRIMARY KEY,
    firstname VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    birth DATE NOT NULL,
    gender CHAR(1) NOT NULL,
    address VARCHAR(255) NOT NULL,
    house_number VARCHAR(20) NOT NULL,
    telephone VARCHAR(30) NOT NULL,
    email VARCHAR(150) NOT NULL,
    register_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);