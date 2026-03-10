
import os
from flask import Flask, redirect, url_for, send_from_directory

def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__, template_folder='templates', static_folder='static')

    # Ensure the target directory exists
    if not os.path.exists('static/videos'):
        os.makedirs('static/videos')

    # Register Blueprints
    from blueprints.tiktok.routes import tiktok_bp
    from blueprints.instagram.routes import instagram_bp
    from blueprints.twitter.routes import twitter_bp
    app.register_blueprint(tiktok_bp, url_prefix='/tiktok')
    app.register_blueprint(instagram_bp, url_prefix='/instagram')
    app.register_blueprint(twitter_bp, url_prefix='/twitter')

    @app.route('/')
    def index():
        return redirect(url_for('tiktok_bp.index'))

    @app.route('/static/<path:path>')
    def send_static(path):
        return send_from_directory('static', path)

    return app

if __name__ == '__main__':
    app = create_app()
    port = int(os.environ.get('PORT', 8080))
    app.run(debug=True, host='0.0.0.0', port=port)
