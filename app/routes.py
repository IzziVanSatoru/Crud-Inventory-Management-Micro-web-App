from flask import Blueprint, request, jsonify, make_response

# Blueprint untuk stock
stock_bp = Blueprint("stock", __name__)

# Simpan data sementara di memory (list of dict)
stocks = []


# Middleware kecil untuk tambahin CORS header ke response
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


# Endpoint utama: GET semua stock, POST tambah/update by body
@stock_bp.route("/stock", methods=["GET", "POST", "OPTIONS"])
def stock_handler():
    if request.method == "OPTIONS":
        return add_cors_headers(make_response())

    if request.method == "GET":
        return add_cors_headers(jsonify(stocks))

    if request.method == "POST":
        data = request.get_json()
        if not data:
            return add_cors_headers(jsonify({"message": "Data kosong"}))

        # Jika ada 'id' yang sama → update data lama
        for s in stocks:
            if s.get("id") == data.get("id"):
                s.update(data)
                return add_cors_headers(jsonify({"message": "Stock updated", "data": s}))

        # Jika id baru → tambah data baru
        stocks.append(data)
        return add_cors_headers(jsonify({"message": "Stock added", "data": data}))


# Endpoint tambahan: POST /stock/<id> untuk update atau hapus
@stock_bp.route("/stock/<int:item_id>", methods=["POST", "OPTIONS"])
def stock_update_by_id(item_id):
    if request.method == "OPTIONS":
        return add_cors_headers(make_response())

    data = request.get_json()
    if not data:
        return add_cors_headers(jsonify({"message": "Data kosong"}))

    # Kalau ada key "hapus" → hapus data
    if data.get("hapus"):
        global stocks
        stocks = [s for s in stocks if s.get("id") != item_id]
        return add_cors_headers(jsonify({"message": f"Stock with id {item_id} deleted"}))

    # Kalau bukan hapus → update
    for s in stocks:
        if s.get("id") == item_id:
            s.update(data)
            return add_cors_headers(jsonify({"message": f"Stock with id {item_id} updated", "data": s}))

    return add_cors_headers(jsonify({"message": f"Stock with id {item_id} not found"}))
