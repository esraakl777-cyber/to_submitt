"""Database configuration reader for MySQL credentials."""
import os
import configparser
from urllib.parse import quote_plus


def get_database_uri() -> str:
    """
    Read MySQL credentials from config.ini and build SQLAlchemy connection URI.
    
    Falls back to DATABASE_URL environment variable if config.ini is not found.
    
    Returns:
        str: SQLAlchemy database URI in format: mysql+pymysql://user:password@host:port/database
    """
    # Check for environment variable first (for deployment flexibility)
    env_uri = os.getenv("DATABASE_URL")
    if env_uri:
        return env_uri
    
    # Read from config.ini
    config = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'config.ini')
    
    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"Configuration file not found at {config_path}. "
            "Please create config.ini with [mysql] section containing: host, port, user, password, database"
        )
    
    config.read(config_path)
    
    if 'mysql' not in config:
        raise ValueError("config.ini must contain a [mysql] section")
    
    # Extract MySQL configuration
    mysql_config = config['mysql']
    host = mysql_config.get('host', 'localhost')
    port = mysql_config.get('port', '3306')
    user = mysql_config.get('user', 'root')
    password = mysql_config.get('password', '')
    database = mysql_config.get('database', 'fittrack')
    
    # URL-encode password to handle special characters
    encoded_password = quote_plus(password)
    
    # Build connection string
    database_uri = f"mysql+pymysql://{user}:{encoded_password}@{host}:{port}/{database}"
    
    return database_uri
