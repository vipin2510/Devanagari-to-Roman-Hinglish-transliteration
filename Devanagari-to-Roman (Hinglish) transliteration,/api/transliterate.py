from flask import Blueprint, request, jsonify
from utils.transliterator import DevanagariTransliterator
from utils.response_handler import ResponseHandler
from utils.validators import validate_text_input, validate_batch_input
import logging

transliterate_bp = Blueprint('transliterate', __name__)
logger = logging.getLogger(__name__)

# Initialize transliterator
transliterator = DevanagariTransliterator()

@transliterate_bp.route('/transliterate', methods=['POST'])
def transliterate_post():
    """
    POST endpoint for single text transliteration
    Expected JSON: {"text": "देवनागरी text"}
    """
    try:
        data = request.get_json()
        
        # Validate input
        validation_result = validate_text_input(data)
        if not validation_result['valid']:
            return ResponseHandler.error(validation_result['message'], 400)
        
        text = validation_result['text']
        
        # Perform transliteration
        result = transliterator.transliterate(text)
        
        if result['success']:
            return ResponseHandler.success({
                'original_text': text,
                'transliterated_text': result['transliterated'],
                'method': 'enhanced_hinglish'
            })
        else:
            return ResponseHandler.error('Transliteration failed', 500)
            
    except Exception as e:
        logger.error(f"Transliteration error: {str(e)}")
        return ResponseHandler.error('Internal server error', 500)

@transliterate_bp.route('/transliterate', methods=['GET'])
def transliterate_get():
    """
    GET endpoint for simple transliteration
    Usage: /transliterate?text=देवनागरी
    """
    try:
        text = request.args.get('text', '').strip()
        
        if not text:
            return ResponseHandler.error(
                'No text parameter provided', 
                400, 
                {'example': '/api/transliterate?text=सुमित्रा'}
            )
        
        result = transliterator.transliterate(text)
        
        if result['success']:
            return ResponseHandler.success({
                'original_text': text,
                'transliterated_text': result['transliterated'],
                'method': 'enhanced_hinglish'
            })
        else:
            return ResponseHandler.error('Transliteration failed', 500)
            
    except Exception as e:
        logger.error(f"GET Transliteration error: {str(e)}")
        return ResponseHandler.error('Internal server error', 500)

@transliterate_bp.route('/batch_transliterate', methods=['POST'])
def batch_transliterate():
    """
    Batch transliteration endpoint
    Expected JSON: {"texts": ["text1", "text2", ...]}
    """
    try:
        data = request.get_json()
        
        validation_result = validate_batch_input(data)
        if not validation_result['valid']:
            return ResponseHandler.error(validation_result['message'], 400)
        
        texts = validation_result['texts']
        results = []
        
        for text in texts:
            result = transliterator.transliterate(text)
            results.append({
                'original': text,
                'transliterated': result['transliterated'] if result['success'] else None,
                'success': result['success'],
                'error': result.get('error')
            })
        
        return ResponseHandler.success({
            'results': results,
            'total_processed': len(results),
            'successful': sum(1 for r in results if r['success'])
        })
        
    except Exception as e:
        logger.error(f"Batch transliteration error: {str(e)}")
        return ResponseHandler.error('Internal server error', 500)
