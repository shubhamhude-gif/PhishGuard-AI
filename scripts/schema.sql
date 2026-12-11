-- ============================================================================
-- PhishGuard AI - Database Schema
-- SQLite Database Schema Definition
-- ============================================================================

-- ============================================================================
-- Table: scan_history
-- Primary table storing metadata about all scans
-- ============================================================================
CREATE TABLE IF NOT EXISTS scan_history (
    scan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_type VARCHAR(20) NOT NULL CHECK (scan_type IN ('url', 'image', 'video', 'qr')),
    scan_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    input_data TEXT,
    threat_score REAL NOT NULL CHECK (threat_score BETWEEN 0 AND 100),
    threat_classification VARCHAR(20) NOT NULL CHECK (threat_classification IN ('safe', 'suspicious', 'malicious')),
    confidence REAL CHECK (confidence BETWEEN 0 AND 1),
    processing_time REAL,
    user_ip VARCHAR(45)
);

-- Indexes for scan_history
CREATE INDEX IF NOT EXISTS idx_scan_timestamp ON scan_history(scan_timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_scan_type ON scan_history(scan_type);
CREATE INDEX IF NOT EXISTS idx_threat_classification ON scan_history(threat_classification);

-- ============================================================================
-- Table: url_scan_results
-- Detailed results for URL scans
-- ============================================================================
CREATE TABLE IF NOT EXISTS url_scan_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    url TEXT NOT NULL,
    bert_prediction VARCHAR(20),
    bert_confidence REAL,
    url_length INTEGER,
    has_ip_address BOOLEAN,
    subdomain_count INTEGER,
    has_suspicious_keywords BOOLEAN,
    is_https BOOLEAN,
    phishing_keywords TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_url_scan_id ON url_scan_results(scan_id);

-- ============================================================================
-- Table: image_scan_results
-- Detailed results for image scans
-- ============================================================================
CREATE TABLE IF NOT EXISTS image_scan_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    filename VARCHAR(255),
    clip_suspicion_score REAL,
    clip_similarity_scores TEXT,
    ocr_text TEXT,
    ocr_detected_urls TEXT,
    ocr_keywords TEXT,
    has_qr_code BOOLEAN,
    qr_data TEXT,
    qr_url TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_image_scan_id ON image_scan_results(scan_id);

-- ============================================================================
-- Table: video_scan_results
-- Detailed results for video scans
-- ============================================================================
CREATE TABLE IF NOT EXISTS video_scan_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    filename VARCHAR(255),
    duration REAL,
    total_frames_analyzed INTEGER,
    frame_extraction_rate REAL,
    highest_risk_frame_number INTEGER,
    highest_risk_score REAL,
    frame_results TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_video_scan_id ON video_scan_results(scan_id);

-- ============================================================================
-- Table: detection_indicators
-- Individual threat indicators detected
-- ============================================================================
CREATE TABLE IF NOT EXISTS detection_indicators (
    indicator_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    indicator_type VARCHAR(50) NOT NULL,
    indicator_value TEXT,
    severity VARCHAR(20) CHECK (severity IN ('low', 'medium', 'high')),
    weight REAL,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_indicator_scan_id ON detection_indicators(scan_id);

-- ============================================================================
-- Table: threat_reports
-- Generated reports
-- ============================================================================
CREATE TABLE IF NOT EXISTS threat_reports (
    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    report_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    report_format VARCHAR(10) CHECK (report_format IN ('pdf', 'json', 'html')),
    report_data TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_report_scan_id ON threat_reports(scan_id);

-- ============================================================================
-- Initial Data / Metadata
-- ============================================================================

-- Database version tracking
CREATE TABLE IF NOT EXISTS schema_version (
    version INTEGER PRIMARY KEY,
    applied_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    description TEXT
);

INSERT INTO schema_version (version, description) 
VALUES (1, 'Initial schema creation');

-- ============================================================================
-- Views (Optional - for convenience)
-- ============================================================================

-- View: Recent scans with full details
CREATE VIEW IF NOT EXISTS recent_scans_view AS
SELECT 
    sh.scan_id,
    sh.scan_type,
    sh.scan_timestamp,
    sh.input_data,
    sh.threat_score,
    sh.threat_classification,
    sh.confidence,
    sh.processing_time
FROM scan_history sh
ORDER BY sh.scan_timestamp DESC
LIMIT 100;

-- View: Statistics summary
CREATE VIEW IF NOT EXISTS statistics_view AS
SELECT 
    COUNT(*) as total_scans,
    COUNT(CASE WHEN scan_type = 'url' THEN 1 END) as url_scans,
    COUNT(CASE WHEN scan_type = 'image' THEN 1 END) as image_scans,
    COUNT(CASE WHEN scan_type = 'video' THEN 1 END) as video_scans,
    COUNT(CASE WHEN scan_type = 'qr' THEN 1 END) as qr_scans,
    COUNT(CASE WHEN threat_classification = 'safe' THEN 1 END) as safe_count,
    COUNT(CASE WHEN threat_classification = 'suspicious' THEN 1 END) as suspicious_count,
    COUNT(CASE WHEN threat_classification = 'malicious' THEN 1 END) as malicious_count,
    AVG(threat_score) as avg_threat_score,
    AVG(processing_time) as avg_processing_time
FROM scan_history;

-- ============================================================================
-- End of Schema
-- ============================================================================
