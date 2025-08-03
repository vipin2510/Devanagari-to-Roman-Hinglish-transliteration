import os

class Config:
    """
    Configuration settings for the application
    """
    
    # API Settings
    API_VERSION = "1.0.0"
    API_TITLE = "Devanagari Transliteration API"
    
    # Rate limiting (texts per request)
    MAX_TEXT_LENGTH = 10000
    MAX_BATCH_SIZE = 100
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # CORS Settings
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')
    
    # Environment
    ENVIRONMENT = os.getenv('ENVIRONMENT', 'production')
    DEBUG = ENVIRONMENT == 'development'