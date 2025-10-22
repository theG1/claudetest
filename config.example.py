# Configuration Template
# Copy this file to config.py and customize as needed

import os
from typing import Optional

class Config:
    """Application configuration"""

    # Database
    DATABASE_URL: str = os.getenv('DATABASE_URL', 'postgresql://localhost/mydb')

    # API Keys (load from environment variables)
    API_KEY: Optional[str] = os.getenv('API_KEY')
    SECRET_KEY: str = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

    # Application
    DEBUG: bool = os.getenv('DEBUG', 'False').lower() == 'true'
    ENV: str = os.getenv('ENV', 'development')
    PORT: int = int(os.getenv('PORT', '8000'))

    # External Services
    REDIS_URL: str = os.getenv('REDIS_URL', 'redis://localhost:6379')


# Example usage:
# from config import Config
# config = Config()
