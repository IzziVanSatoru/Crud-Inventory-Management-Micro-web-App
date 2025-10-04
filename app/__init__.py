from flask import Flask

def create_app():
    app = Flask(__name__)

    # Import routes
    from app.routes import stock_bp
    app.register_blueprint(stock_bp)

    # Tambah header CORS manual biar frontend (localhost:5173) bisa akses
    @app.after_request
    def apply_cors(response):
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        return response

    # Disable 404 & Method Not Allowed → kasih pesan custom
    @app.errorhandler(404)
    def not_found(e):
        return {"message": "Endpoint hanya tersedia /stock (GET & POST)"}, 200

    @app.errorhandler(405)
    def method_not_allowed(e):
        return {"message": "Hanya GET & POST yang diijinkan"}, 200

    return app
