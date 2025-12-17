from playwright.sync_api import sync_playwright
from axe_core_python.sync_playwright import Axe
import json
import logging

logger = logging.getLogger(__name__)

class WCAGScanner:
    def __init__(self):
        self.playwright = None
        self.browser = None

    def __enter__(self):
        self.playwright = sync_playwright().start()
        # Launch browser - headless by default
        self.browser = self.playwright.chromium.launch(headless=True)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    def scan_url(self, url):
        """
        Scans a single URL using Playwright and Axe-core.
        Returns a dictionary with the results.
        """
        page = None
        try:
            page = self.browser.new_page()
            # Navigate to URL
            page.goto(url, wait_until="networkidle", timeout=60000) # 60s timeout
            
            # Run Axe analysis
            # Run Axe analysis
            axe = Axe()
            results = axe.run(page)
            
            # Process results for summary
            violations = results.get('violations', [])
            violation_count = len(violations)
            
            risk_score = 0
            # Simple risk calculation
            for v in violations:
                impact = v.get('impact')
                if impact == 'critical':
                    risk_score += 5
                elif impact == 'serious':
                    risk_score += 3
                elif impact == 'moderate':
                    risk_score += 1
                else:
                    risk_score += 0.5
            
            risk_level = 'low'
            if risk_score >= 20:
                risk_level = 'high'
            elif risk_score >= 5:
                risk_level = 'medium'

            return {
                'url': url,
                'status_code': 200, # Approximate, since goto succeeded
                'title': page.title(),
                'risk_score': risk_score,
                'risk_level': risk_level,
                'has_violations': violation_count > 0,
                'violation_count': violation_count,
                'axe_report': json.dumps(results)
            }

        except Exception as e:
            logger.error(f"Error scanning {url}: {e}")
            return {
                'url': url,
                'status_code': 0,
                'title': 'Error',
                'risk_score': 0,
                'risk_level': 'error',
                'has_violations': False,
                'violation_count': 0,
                'axe_report': json.dumps({'error': str(e)})
            }
        finally:
            if page:
                page.close()
