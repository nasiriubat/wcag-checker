import os
from openai import OpenAI
import json
import logging

logger = logging.getLogger(__name__)

client = None
if os.environ.get('OPENAI_API_KEY'):
    client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

def get_fix_suggestion(violation_json):
    """
    Sends violation data to OpenAI to get a fix suggestion.
    """
    if not client:
        return "OpenAI API Key not configured."
    
    try:
        violation = json.loads(violation_json) if isinstance(violation_json, str) else violation_json
        
        prompt = f"""
        You are an Accessibility Expert. Analyze the following WCAG violation and provide a code fix and explanation.
        
        Violation: {violation.get('help')}
        Description: {violation.get('description')}
        Impact: {violation.get('impact')}
        
        HTML Snippet affecting the issue:
        {json.dumps(violation.get('nodes', []), indent=2)}
        
        Provide a concise solution with code examples.
        """
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful expert assistant for web accessibility."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        logger.error(f"OpenAI error: {e}")
        return f"Error generating suggestion: {str(e)}"

def get_scan_summary(scan_results_summary):
    """
    Generates a high-level summary of the scan.
    scan_results_summary should be a dict with counts, top violations etc.
    """
    if not client:
        return "OpenAI API Key not configured."

    try:
        prompt = f"Summarize these WCAG scan results in 3 sentences, highlighting the critical areas to focus on: {scan_results_summary}"
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a web accessibility auditor."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return response.choices[0].message.content
    except Exception as e:
        return "Error generating summary."
