from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """
    Main API entry point with available endpoints
    """
    return jsonify({
        'message': 'Devanagari Transliteration & Search API',
        'version': '1.0.0',
        'status': 'active',
        'endpoints': {
            'transliteration': {
                'POST /api/transliterate': 'Single text transliteration',
                'GET /api/transliterate?text=...': 'Simple transliteration',
                'POST /api/batch_transliterate': 'Batch transliteration'
            },
            'search': {
                'POST /api/search': 'Search functionality (coming soon)',
                'GET /api/search?q=...': 'Quick search (coming soon)'
            },
            'health': {
                'GET /api/health': 'Health check'
            }
        }
    })

@app.route('/health')
def health():
    """
    Health check endpoint
    """
    return jsonify({
        'status': 'healthy',
        'service': 'transliteration-api',
        'version': '1.0.0'
    })

# Import and register blueprints
from .transliterate import transliterate_bp
from .search import search_bp

app.register_blueprint(transliterate_bp, url_prefix='/api')
app.register_blueprint(search_bp, url_prefix='/api')

# Export for Vercel
def handler(request):
    return app(request.environ, lambda status, headers: None)