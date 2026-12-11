-- PhishGuard AI application schema (extends scripts/schema.sql concepts)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME
);

CREATE TABLE IF NOT EXISTS scan_history (
    scan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    scan_type VARCHAR(20) NOT NULL CHECK (scan_type IN ('url', 'image', 'video', 'qr', 'logo')),
    scan_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    input_data TEXT,
    filename VARCHAR(255),
    threat_score REAL CHECK (threat_score BETWEEN 0 AND 100),
    threat_classification VARCHAR(20) CHECK (threat_classification IN ('safe', 'suspicious', 'malicious', 'unknown')),
    threat_level VARCHAR(20),
    confidence REAL,
    confidence_score REAL CHECK (confidence_score BETWEEN 0 AND 100),
    status VARCHAR(20),
    processing_time REAL,
    user_ip VARCHAR(45),
    result_json TEXT,
    module_results_json TEXT,
    extracted_json TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS idx_scan_user ON scan_history(user_id, scan_timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_scan_type ON scan_history(scan_type);
CREATE INDEX IF NOT EXISTS idx_scan_classification ON scan_history(threat_classification);

CREATE TABLE IF NOT EXISTS detection_indicators (
    indicator_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    indicator_type VARCHAR(80) NOT NULL,
    indicator_value TEXT,
    severity VARCHAR(20) CHECK (severity IN ('low', 'medium', 'high', 'info')),
    weight REAL,
    source VARCHAR(80),
    explanation TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_indicator_scan ON detection_indicators(scan_id);

CREATE TABLE IF NOT EXISTS threat_reports (
    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    user_id INTEGER,
    report_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    report_format VARCHAR(10) CHECK (report_format IN ('pdf', 'csv', 'json')),
    file_path TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL
);
CREATE INDEX IF NOT EXISTS idx_report_scan ON threat_reports(scan_id);

CREATE TABLE IF NOT EXISTS audit_log (
    audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    action VARCHAR(80) NOT NULL,
    details TEXT,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL
);
CREATE INDEX IF NOT EXISTS idx_audit_user ON audit_log(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS schema_version (
    version INTEGER PRIMARY KEY,
    applied_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    description TEXT
);
INSERT OR IGNORE INTO schema_version (version, description) VALUES (2, 'Application schema with auth and scan results');
