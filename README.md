# WCAG Accessibility Checker

A comprehensive web application for scanning and analyzing websites for WCAG (Web Content Accessibility Guidelines) compliance violations.

## Overview

This system automatically scans websites for accessibility violations using the Axe-core accessibility testing engine. It supports multiple scan types, provides detailed violation reports, and offers AI-powered fix suggestions.

## How WCAG Violation Checking Works

### Architecture Overview

The system uses a multi-stage process to check WCAG compliance:

1. **URL Discovery** - Gathers URLs to scan based on scan type
2. **Page Rendering** - Uses Playwright to render pages in a real browser
3. **Accessibility Analysis** - Runs Axe-core engine to detect violations
4. **Risk Assessment** - Calculates risk scores and categorizes violations
5. **Report Generation** - Stores results and generates detailed reports

### Detailed Workflow

#### Step 1: Scan Initiation

When a user initiates a scan:

1. User submits a URL and selects scan type (Sitemap, Domain Crawl, or Single Page)
2. System creates a `Scan` record in the database with status `pending`
3. A background thread is started to process the scan asynchronously
4. User is redirected to the results page which polls for updates

**Files involved:**
- `routes.py` - Handles HTTP requests (`/scan/new` endpoint)
- `scanner/manager.py` - Manages scan lifecycle (`start_scan_thread()`)

#### Step 2: URL Discovery

Based on the scan type, the system gathers URLs to scan:

**Sitemap Scan:**
- Parses XML sitemap(s) recursively
- Handles sitemap indexes (nested sitemaps)
- Extracts all `<url><loc>` entries
- Deduplicates URLs

**Domain Crawl:**
- Starts from the provided URL
- Crawls internal links using breadth-first search
- Tracks link relationships (source URL and link text)
- Limits to 50 pages by default
- Only follows links within the same domain

**Single Page:**
- Scans only the provided URL

**Files involved:**
- `scanner/sitemap_parser.py` - Parses XML sitemaps
- `scanner/crawler.py` - Crawls domain links
- `scanner/manager.py` - Orchestrates URL gathering

#### Step 3: Page Scanning with Axe-core

For each URL discovered:

1. **Browser Initialization:**
   - Launches Chromium browser using Playwright (headless mode)
   - Creates a new page context

2. **Page Loading:**
   - Navigates to the URL with `networkidle` wait condition
   - Waits up to 60 seconds for page to fully load
   - Ensures all resources (CSS, JS, images) are loaded

3. **Accessibility Testing:**
   - Injects Axe-core JavaScript library into the page
   - Runs Axe accessibility analysis on the fully rendered DOM
   - Axe-core checks against WCAG 2.1 Level A and AA rules
   - Detects violations in:
     - ARIA attributes
     - Color contrast
     - Keyboard navigation
     - Screen reader compatibility
     - Form labels
     - Image alt text
     - Heading hierarchy
     - And 50+ other accessibility rules

4. **Result Processing:**
   - Extracts violation data from Axe results
   - Counts total violations
   - Calculates risk score based on violation impact levels:
     - Critical: +5 points
     - Serious: +3 points
     - Moderate: +1 point
     - Minor: +0.5 points
   - Categorizes risk level:
     - High: Risk score ≥ 20
     - Medium: Risk score ≥ 5
     - Low: Risk score < 5

5. **Data Storage:**
   - Creates `ScanResult` record with:
     - URL, title, status code
     - Risk score and level
     - Violation count
     - Full Axe report (JSON)
   - Stores link metadata if available (`PageLink` records)
   - Commits to database after each page scan

**Files involved:**
- `scanner/wcag_runner.py` - Core scanning logic (`WCAGScanner` class)
- `scanner/manager.py` - Processes URLs and saves results

#### Step 4: Violation Analysis

Each violation detected by Axe-core contains:

- **Rule ID**: Unique identifier (e.g., "color-contrast", "aria-hidden-focus")
- **Description**: What the violation is
- **Impact Level**: critical, serious, moderate, or minor
- **Help Text**: Guidance on fixing the issue
- **Help URL**: Link to detailed documentation
- **Affected Nodes**: Array of DOM elements with violations
  - HTML snippet
  - CSS selector (target)
  - Failure summary

**Files involved:**
- `scanner/wcag_runner.py` - Processes Axe results
- `models.py` - Data models (`ScanResult`, `Scan`)

#### Step 5: Results Display

Users can view results at multiple levels:

1. **Scan Summary Page** (`/scan/<id>`):
   - Overview statistics (total pages, high/medium/low risk counts)
   - Table of all scanned pages
   - Real-time progress updates during scanning
   - Export options (CSV, PDF)

2. **Page Detail View** (`/scan/<id>/result/<result_id>`):
   - Detailed violation report for a single page
   - Expandable accordion for each violation
   - Affected HTML elements with code snippets
   - AI-powered fix suggestions (optional)

3. **Reports List** (`/reports`):
   - All scans with quick actions
   - Filter and search capabilities

**Files involved:**
- `routes.py` - API endpoints
- `templates/results.html` - Results listing
- `templates/detail.html` - Detailed violation view

#### Step 6: AI Fix Suggestions (Optional)

For each violation, users can request AI-powered fix suggestions:

1. User clicks "Ask AI for Fix" button
2. Violation data is sent to OpenAI API
3. AI analyzes the violation and provides:
   - Explanation of the issue
   - Code fix examples
   - Best practices
4. Suggestion is displayed to the user

**Files involved:**
- `services/ai_service.py` - OpenAI integration
- `routes.py` - `/scan/<id>/result/<id>/ai-fix` endpoint

## Technical Stack

### Core Technologies

- **Flask**: Web framework
- **Playwright**: Browser automation for rendering pages
- **Axe-core**: Accessibility testing engine (via `axe-core-python`)
- **SQLite**: Database for storing scan results
- **BeautifulSoup4**: HTML parsing for sitemap and crawling
- **OpenAI API**: AI-powered fix suggestions (optional)

### Key Libraries

- `playwright`: Headless browser automation
- `axe-core-python`: Python wrapper for Axe accessibility engine
- `flask-sqlalchemy`: Database ORM
- `beautifulsoup4`: HTML/XML parsing
- `requests`: HTTP requests for sitemap/crawling

## WCAG Rules Checked

The Axe-core engine checks compliance with:

- **WCAG 2.1 Level A**: Basic accessibility requirements
- **WCAG 2.1 Level AA**: Enhanced accessibility (most common standard)

### Common Violations Detected

1. **Color Contrast**: Text must meet minimum contrast ratios
2. **ARIA Attributes**: Proper use of ARIA roles and properties
3. **Keyboard Navigation**: All interactive elements must be keyboard accessible
4. **Form Labels**: Input fields must have associated labels
5. **Image Alt Text**: Images must have descriptive alt attributes
6. **Heading Hierarchy**: Proper h1-h6 structure
7. **Focus Indicators**: Visible focus states for keyboard users
8. **Landmark Regions**: Proper use of semantic HTML5 elements
9. **Link Purpose**: Links must have descriptive text
10. **Page Titles**: Each page must have a unique, descriptive title

## Database Schema

### Scan Table
- `id`: Primary key
- `target_url`: URL being scanned
- `scan_type`: 'sitemap', 'domain', or 'single'
- `status`: 'pending', 'running', 'completed', 'failed'
- `created_at`: Timestamp
- `urls_scanned`: Total number of URLs discovered

### ScanResult Table
- `id`: Primary key
- `scan_id`: Foreign key to Scan
- `url`: Scanned page URL
- `title`: Page title
- `status_code`: HTTP status code
- `risk_score`: Calculated risk score
- `risk_level`: 'high', 'medium', 'low', or 'error'
- `has_violations`: Boolean flag
- `violation_count`: Number of violations found
- `axe_report`: Full JSON report from Axe-core
- `created_at`: Timestamp

### PageLink Table
- `id`: Primary key
- `scan_result_id`: Foreign key to ScanResult
- `source_url`: URL where link was found
- `link_text`: Text of the anchor tag

## Scan Types Explained

### 1. Sitemap Scan
- **Input**: URL to sitemap.xml
- **Process**: Parses XML, extracts all URLs
- **Use Case**: Comprehensive site-wide scanning
- **Advantages**: Fast, complete coverage if sitemap is up-to-date

### 2. Domain Crawl
- **Input**: Starting URL
- **Process**: Crawls internal links starting from URL
- **Use Case**: Discovery of all pages on a site
- **Advantages**: Finds pages not in sitemap
- **Limitations**: Limited to 50 pages, only internal links

### 3. Single Page
- **Input**: Single URL
- **Process**: Scans only that page
- **Use Case**: Quick check of specific page
- **Advantages**: Fastest option

## Risk Scoring Algorithm

The system calculates a risk score for each page:

```python
risk_score = 0
for violation in violations:
    if violation.impact == 'critical':
        risk_score += 5
    elif violation.impact == 'serious':
        risk_score += 3
    elif violation.impact == 'moderate':
        risk_score += 1
    else:
        risk_score += 0.5

if risk_score >= 20:
    risk_level = 'high'
elif risk_score >= 5:
    risk_level = 'medium'
else:
    risk_level = 'low'
```

## Export Options

### CSV Export
- Simple table format
- Columns: URL, Risk Level, Violations, Status
- Suitable for spreadsheet analysis

### PDF Report
- Professional formatted report
- Summary statistics
- High/Medium risk sections
- Complete results table
- Generated using Playwright's PDF capabilities

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install Playwright Browsers

The system requires Chromium browser for Playwright:

```bash
playwright install chromium
```

### Step 3: Environment Variables (Optional)

For AI-powered fix suggestions, set your OpenAI API key:

**Windows:**
```bash
set OPENAI_API_KEY=your_key_here
```

**Linux/Mac:**
```bash
export OPENAI_API_KEY=your_key_here
```

Or create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

### Step 4: Initialize Database

Run the application once to create the database:

```bash
python app.py
```

This will create `instance/wcag_checker.db` SQLite database file.

### Step 5: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage Flow

1. **Start Scan**: 
   - Navigate to the home page
   - Enter URL and select scan type (Sitemap, Domain Crawl, or Single Page)
   - Click "Start Scan"

2. **Monitor Progress**: 
   - View real-time updates as pages are scanned
   - See progress bar and statistics

3. **Review Results**: 
   - Browse violations by page
   - Filter by risk level
   - View summary statistics

4. **Analyze Violations**: 
   - Click "View Report" for detailed violation information
   - Expand accordion items to see affected HTML elements
   - Review code snippets and failure summaries

5. **Get Fixes**: 
   - Click "Ask AI for Fix" to get AI-powered suggestions (requires OpenAI API key)
   - Or manually review violation help URLs

6. **Export Reports**: 
   - Download CSV for spreadsheet analysis
   - Generate PDF report for documentation
   - Use browser print function as alternative

## Features

- ✅ **Multiple Scan Types**: Sitemap, domain crawl, or single page
- ✅ **Real-time Progress**: Live updates during scanning
- ✅ **Detailed Reports**: Comprehensive violation details with code snippets
- ✅ **Risk Assessment**: Automatic risk scoring and categorization
- ✅ **Export Options**: CSV and PDF report generation
- ✅ **AI Suggestions**: Optional AI-powered fix recommendations
- ✅ **Link Tracking**: Tracks where pages were discovered
- ✅ **Modern UI**: Clean, responsive interface
- ✅ **Report History**: View all past scans

## Limitations

- Requires JavaScript-enabled pages to fully render
- Some violations may require manual verification
- Dynamic content loaded after initial render may not be detected
- Rate limiting may affect large scans
- Domain crawl limited to 50 pages
- PDF generation requires Playwright browsers to be installed

## Troubleshooting

### PDF Generation Fails

If PDF generation fails, ensure Playwright browsers are installed:

```bash
playwright install chromium
```

### Scan Hangs or Times Out

- Check network connectivity
- Verify URLs are accessible
- Some pages may take longer to load
- Check browser console for errors

### AI Suggestions Not Working

- Verify `OPENAI_API_KEY` environment variable is set
- Check API key is valid and has credits
- Review error messages in browser console

## Project Structure

```
wcag-checker/
├── app.py                 # Flask application entry point
├── routes.py              # API routes and endpoints
├── models.py              # Database models
├── extensions.py          # Flask extensions setup
├── requirements.txt       # Python dependencies
├── scanner/
│   ├── manager.py        # Scan orchestration
│   ├── wcag_runner.py    # Core WCAG scanning logic
│   ├── crawler.py        # Domain crawling
│   └── sitemap_parser.py # Sitemap parsing
├── services/
│   ├── ai_service.py     # OpenAI integration
│   └── pdf_service.py    # PDF generation
└── templates/
    ├── base.html         # Base template
    ├── index.html        # Home page
    ├── results.html      # Scan results
    ├── detail.html       # Violation details
    ├── reports.html      # Reports list
    └── pdf_report.html   # PDF template
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- **Axe-core**: Accessibility testing engine by Deque Systems
- **Playwright**: Browser automation by Microsoft
- **Flask**: Web framework
- **Bootstrap**: UI framework

## Future Enhancements

- Parallel scanning for faster processing
- Custom WCAG rule configuration
- Scheduled/recurring scans
- Email notifications
- Integration with CI/CD pipelines
- More detailed violation categorization
- Support for WCAG 2.2 and 3.0
- Batch scanning capabilities

