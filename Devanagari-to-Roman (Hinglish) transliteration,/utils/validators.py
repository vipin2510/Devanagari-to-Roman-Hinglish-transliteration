def validate_text_input(data):
    """
    Validate single text input
    """
    if not data:
        return {'valid': False, 'message': 'No JSON data provided'}
    
    text = data.get('text', '').strip()
    
    if not text:
        return {'valid': False, 'message': 'No text provided for transliteration'}
    
    if len(text) > 10000:  # Limit text length
        return {'valid': False, 'message': 'Text too long (max 10000 characters)'}
    
    return {'valid': True, 'text': text}

def validate_batch_input(data):
    """
    Validate batch input
    """
    if not data:
        return {'valid': False, 'message': 'No JSON data provided'}
    
    texts = data.get('texts', [])
    
    if not texts or not isinstance(texts, list):
        return {'valid': False, 'message': 'No texts array provided'}
    
    if len(texts) > 100:  # Limit batch size
        return {'valid': False, 'message': 'Too many texts (max 100 per batch)'}
    
    # Filter out empty/invalid texts
    valid_texts = [t.strip() for t in texts if isinstance(t, str) and t.strip()]
    
    if not valid_texts:
        return {'valid': False, 'message': 'No valid texts provided'}
    
    return {'valid': True, 'texts': valid_texts}