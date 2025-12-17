import os
from flask import Flask, render_template
from extensions import db
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///wcag_checker.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    
    from routes import main_bp
    app.register_blueprint(main_bp)

    # @app.route('/')
    # def index():
    #     return render_template('index.html')

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    
    # Get port from environment variable, default to 5000
    port_str = os.getenv('PORT', '5000')
    try:
        port = int(port_str) if port_str else 5000
    except (ValueError, TypeError):
        port = 5000
        print(f"Warning: Invalid PORT value '{port_str}', using default 5000")
    
    # Get debug mode from environment variable
    debug = os.getenv('FLASK_ENV', 'development').lower() == 'development'
    
    print(f"Starting WCAG Checker on port {port} (debug={debug})")
    app.run(debug=debug, host='0.0.0.0', port=port)
