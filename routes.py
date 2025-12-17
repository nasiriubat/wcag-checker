from flask import Blueprint, render_template, request, jsonify, redirect, url_for, Response, current_app
from extensions import db
from models import Scan, ScanResult, PageLink
from scanner.manager import start_scan_thread
from services.ai_service import get_fix_suggestion
from services.pdf_service import generate_pdf_report
import json
import csv
import io

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    recent_scans = Scan.query.order_by(Scan.created_at.desc()).limit(5).all()
    return render_template('index.html', recent_scans=recent_scans)

@main_bp.route('/reports')
def list_reports():
    scans = Scan.query.order_by(Scan.created_at.desc()).all()
    return render_template('reports.html', scans=scans)

@main_bp.route('/scan/new', methods=['POST'])
def new_scan():
    target_url = request.form.get('url')
    scan_type = request.form.get('type') # sitemap, domain, single
    
    if not target_url:
        return jsonify({'error': 'URL is required'}), 400
        
    scan = Scan(target_url=target_url, scan_type=scan_type)
    db.session.add(scan)
    db.session.commit()
    
    # Start background task
    start_scan_thread(scan.id)
    
    return jsonify({'scan_id': scan.id, 'status': 'started'})

@main_bp.route('/scan/<int:scan_id>')
def scan_results(scan_id):
    scan = Scan.query.get_or_404(scan_id)
    # Check if this is an API request (polling) or page load
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'status': scan.status,
            'urls_scanned': scan.urls_scanned,
            'results_count': len(scan.results)
        })
        
    return render_template('results.html', scan=scan)

@main_bp.route('/scan/<int:scan_id>/details')
def scan_details_api(scan_id):
    # For datatables
    scan = Scan.query.get_or_404(scan_id)
    results = []
    for r in scan.results:
        results.append({
            'id': r.id,
            'url': r.url,
            'risk_level': r.risk_level,
            'violation_count': r.violation_count,
            'status_code': r.status_code,
            'details_url': url_for('main.result_detail', scan_id=scan.id, result_id=r.id)
        })
    return jsonify({'data': results})

@main_bp.route('/scan/<int:scan_id>/result/<int:result_id>')
def result_detail(scan_id, result_id):
    result = ScanResult.query.get_or_404(result_id)
    report = json.loads(result.axe_report)
    return render_template('detail.html', result=result, report=report, scan=result.scan)

@main_bp.route('/scan/<int:scan_id>/result/<int:result_id>/ai-fix', methods=['POST'])
def ai_fix_suggestion(scan_id, result_id):
    violation_data = request.json.get('violation_data')
    suggestion = get_fix_suggestion(violation_data)
    return jsonify({'suggestion': suggestion})

@main_bp.route('/db/clear', methods=['POST'])
def clear_db():
    try:
        db.session.query(PageLink).delete()
        db.session.query(ScanResult).delete()
        db.session.query(Scan).delete()
        db.session.commit()
        return jsonify({'status': 'ok'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@main_bp.route('/scan/<int:scan_id>/export/csv')
def export_csv(scan_id):
    scan = Scan.query.get_or_404(scan_id)
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['URL', 'Risk Level', 'Violations', 'Status'])
    
    for res in scan.results:
        writer.writerow([res.url, res.risk_level, res.violation_count, res.status_code])
        
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=scan_report.csv"}
    )

@main_bp.route('/scan/<int:scan_id>/export/pdf')
def export_pdf(scan_id):
    scan = Scan.query.get_or_404(scan_id)
    pdf_file = generate_pdf_report(scan)
    
    if not pdf_file:
        return render_template('pdf_error.html', scan=scan), 500
    
    return Response(
        pdf_file,
        mimetype="application/pdf",
        headers={"Content-disposition": f"attachment; filename=wcag_report_{scan.id}.pdf"}
    )
