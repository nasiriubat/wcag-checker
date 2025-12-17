from datetime import datetime
from extensions import db

class Scan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    target_url = db.Column(db.String(500), nullable=False)
    scan_type = db.Column(db.String(50), nullable=False) # 'sitemap', 'domain', 'single'
    status = db.Column(db.String(50), default='pending') # pending, running, completed, failed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    urls_scanned = db.Column(db.Integer, default=0)
    
    results = db.relationship('ScanResult', backref='scan', lazy=True, cascade="all, delete-orphan")

class ScanResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    scan_id = db.Column(db.Integer, db.ForeignKey('scan.id'), nullable=False)
    url = db.Column(db.String(500), nullable=False)
    title = db.Column(db.String(500))
    status_code = db.Column(db.Integer)
    risk_score = db.Column(db.Integer, default=0)
    risk_level = db.Column(db.String(20), default='low')
    has_violations = db.Column(db.Boolean, default=False)
    violation_count = db.Column(db.Integer, default=0)
    axe_report = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship to links (where this page was linked FROM)
    linked_from = db.relationship('PageLink', backref='target_page', lazy=True, cascade="all, delete-orphan")

class PageLink(db.Model):
    """
    Tracks where a URL was found. 
    Source is the page that contained the link.
    Target is the Result object of the page being linked to.
    """
    id = db.Column(db.Integer, primary_key=True)
    scan_result_id = db.Column(db.Integer, db.ForeignKey('scan_result.id'), nullable=False) # The page being pointed TO
    source_url = db.Column(db.String(500), nullable=False) # The URL where the link was found
    link_text = db.Column(db.String(500)) # The text of the anchor tag
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
