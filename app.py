from flask import Flask, render_template, send_from_directory
import os

# Create Flask application
app = Flask(__name__, template_folder='templates', static_folder='static')

# CRITICAL FOR NAMECHEAP: This is the WSGI entry point
application = app

# ============ ROUTES ============
@app.route('/')
def get_home_page():
    return render_template("home_page.html")

@app.route('/events/')
def get_events_page():
    return render_template("events_page.html")

# ============ STATIC FILES ============
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

# ============ ERROR HANDLERS ============
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500

# ============ LOCAL DEVELOPMENT ============
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)