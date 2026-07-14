
import os
from app import create_app

# Create Flask application
app = create_app()
# Perform post-creation setup (DB init, scheduler)
try:
    from app import setup_app
    setup_app(app)
except Exception:
    pass

if __name__ == '__main__':
    # Get configuration
    config_name = os.getenv('FLASK_ENV', 'development')
    port = int(os.getenv('BACKEND_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    print(f"Starting Urban Air Quality Predictor API in {config_name} mode...")
    print(f"Server running on http://localhost:{port}")
    
    # Run the application
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
   