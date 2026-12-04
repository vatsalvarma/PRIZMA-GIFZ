CREATE TABLE IF NOT EXISTS enquiries (
 reference VARCHAR(255) PRIMARY KEY, company VARCHAR(120) NOT NULL, email VARCHAR(180) NOT NULL,
 phone VARCHAR(24), quantity INT NOT NULL, pin VARCHAR(6) NOT NULL, notes VARCHAR(2000),
 selection VARCHAR(400) NOT NULL, design_json VARCHAR(1000), logo_id VARCHAR(36), created_at DATETIME(6) NOT NULL,
 INDEX idx_created(created_at), INDEX idx_company(company), INDEX idx_email(email)
) DEFAULT CHARSET=utf8mb4;
