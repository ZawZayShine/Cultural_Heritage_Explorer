CREATE DATABASE IF NOT EXISTS cultural_explorer;

USE cultural_explorer;

CREATE TABLE ethnic_groups (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    region VARCHAR(255),
    population VARCHAR(100),
    language VARCHAR(100),
    lifestyle TEXT,
    description TEXT
);

CREATE TABLE clothing (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ethnic_group_id INT,
    name VARCHAR(150),
    description TEXT,
    image VARCHAR(255),
    FOREIGN KEY (ethnic_group_id)
        REFERENCES ethnic_groups(id)
);

CREATE TABLE festivals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ethnic_group_id INT,
    name VARCHAR(150),
    description TEXT,
    festival_date VARCHAR(100),
    FOREIGN KEY (ethnic_group_id)
        REFERENCES ethnic_groups(id)
);

CREATE TABLE festival_timeline (
    id INT AUTO_INCREMENT PRIMARY KEY,
    festival_id INT,
    step_order INT,
    title VARCHAR(150),
    description TEXT,
    image VARCHAR(255),
    FOREIGN KEY (festival_id)
        REFERENCES festivals(id)
);

CREATE TABLE traditions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ethnic_group_id INT,
    title VARCHAR(150),
    description TEXT,
    FOREIGN KEY (ethnic_group_id)
        REFERENCES ethnic_groups(id)
);

CREATE TABLE cultural_stories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ethnic_group_id INT,
    title VARCHAR(200),
    description TEXT,
    historical_background TEXT,
    cultural_significance TEXT,
    FOREIGN KEY (ethnic_group_id)
        REFERENCES ethnic_groups(id)
);

CREATE TABLE cultural_media (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ethnic_group_id INT,
    media_type VARCHAR(50),
    media_path VARCHAR(255),
    description TEXT,
    FOREIGN KEY (ethnic_group_id)
        REFERENCES ethnic_groups(id)
);