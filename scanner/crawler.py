import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import logging
from collections import deque

logger = logging.getLogger(__name__)

def crawl_domain(start_url, max_pages=100):
    """
    Crawls a domain starting from start_url.
    Returns a list of unique internal URLs.
    """
    domain = urlparse(start_url).netloc
    visited = set()
    queue = deque([start_url])
    found_urls_set = {start_url}
    results = [{'url': start_url, 'source_url': 'Start URL', 'link_text': 'N/A'}]
    
    while queue and len(found_urls_set) < max_pages:
        url = queue.popleft()
        if url in visited:
            continue
            
        visited.add(url)
        
        try:
            response = requests.get(url, timeout=5)
            # Only parse HTML
            if 'text/html' not in response.headers.get('Content-Type', ''):
                continue
                
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for link in soup.find_all('a', href=True):
                href = link['href']
                full_url = urljoin(url, href)
                parsed_url = urlparse(full_url)
                
                # Internal links only, ignore fragments/queries for simplicity or keep query if significant
                clean_url = full_url.split('#')[0]
                
                if parsed_url.netloc == domain and clean_url not in visited:
                    if clean_url not in found_urls_set:
                        queue.append(clean_url)
                        found_urls_set.add(clean_url)
                        
                        # Store metadata
                        results.append({
                            'url': clean_url,
                            'source_url': url,
                            'link_text': link.get_text(strip=True)[:100] # Truncate if too long
                        })
                        
        except Exception as e:
            logger.error(f"Error crawling {url}: {e}")
            
    return results
