import requests
from bs4 import BeautifulSoup
import logging

logger = logging.getLogger(__name__)

def parse_sitemap(sitemap_url):
    """
    Parses a sitemap XML URL and returns a list of URLs.
    Handles nested sitemaps (sitemap index).
    """
    urls = []
    try:
        response = requests.get(sitemap_url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'xml')
        
        # Check if it's a sitemap index
        sitemap_tags = soup.find_all('sitemap')
        if sitemap_tags:
            for sm in sitemap_tags:
                loc = sm.find('loc').text
                if loc:
                    urls.extend(parse_sitemap(loc))
        else:
            # Regular sitemap
            url_tags = soup.find_all('url')
            for url_tag in url_tags:
                loc = url_tag.find('loc').text
                if loc:
                    urls.append(loc)
                    
    except Exception as e:
        logger.error(f"Error parsing sitemap {sitemap_url}: {e}")
        
    return list(set(urls)) # Deduplicate
