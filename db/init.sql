CREATE TABLE IF NOT EXISTS feedback (
    id int AUTO_INCREMENT PRIMARY KEY,
    author VARCHAR(255) DEFAULT NULL,
    feedback TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

INSERT INTO feedback (author, feedback) VALUES
('Alice', 'Great service!'),
('Bob', 'Could be improved.'),
('Charlie', 'Loved the experience!');