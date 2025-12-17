import threading
import time
from app import create_app
from extensions import db
from models import Scan, ScanResult, PageLink
from scanner.sitemap_parser import parse_sitemap
from scanner.crawler import crawl_domain
from scanner.wcag_runner import WCAGScanner
import logging

logger = logging.getLogger(__name__)

def run_scan_in_background(scan_id):
    """
    Wrapper to run the scan function in a thread with application context.
    """
    app = create_app()
    with app.app_context():
        perform_scan(scan_id)

def perform_scan(scan_id):
    scan = Scan.query.get(scan_id)
    if not scan:
        logger.error(f"Scan {scan_id} not found.")
        return

    try:
        scan.status = 'running'
        db.session.commit()
        
        target = scan.target_url
        urls_to_scan = []
        
        # 1. Gather URLs
        if scan.scan_type == 'sitemap':
            urls_to_scan = [{'url': u} for u in parse_sitemap(target)] # Normalize to objects
        elif scan.scan_type == 'domain':
            urls_to_scan = crawl_domain(target, max_pages=50)
        elif scan.scan_type == 'single':
            urls_to_scan = [{'url': target, 'source_url': 'Direct Input', 'link_text': 'N/A'}]
            
        # Update url count
        scan.urls_scanned = len(urls_to_scan)
        db.session.commit()
        
        # 2. Process URLs
        with WCAGScanner() as scanner:
            for item in urls_to_scan:
                url = item['url']
                # Check cancellation or other states if needed
                
                result_data = scanner.scan_url(url)
                
                scan_result = ScanResult(
                    scan_id=scan.id,
                    url=result_data['url'],
                    title=result_data['title'],
                    status_code=result_data['status_code'],
                    risk_score=result_data['risk_score'],
                    risk_level=result_data['risk_level'],
                    has_violations=result_data['has_violations'],
                    violation_count=result_data['violation_count'],
                    axe_report=result_data['axe_report']
                )
                db.session.add(scan_result)
                db.session.flush() # Get ID
                
                # Save Link Metadata if available
                if 'source_url' in item:
                    link = PageLink(
                        scan_result_id=scan_result.id,
                        source_url=item.get('source_url'),
                        link_text=item.get('link_text')
                    )
                    db.session.add(link)
                
                # Commit frequently so UI updates
                db.session.commit()
                
        scan.status = 'completed'
        db.session.commit()
        
    except Exception as e:
        logger.error(f"Scan failed: {e}")
        scan.status = 'failed'
        db.session.commit()

def start_scan_thread(scan_id):
    thread = threading.Thread(target=run_scan_in_background, args=(scan_id,))
    thread.start()
    return thread
