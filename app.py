"""La Gran Ceiba Gastrobar — servidor de producción para Railway."""
import os
from flask import Flask, send_from_directory, request, jsonify

app = Flask(
    __name__,
    static_folder="statics",
    static_url_path="/statics",
)


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/healthz")
def healthz():
    return {"status": "ok"}


@app.route("/api/reservas", methods=["POST"])
def reservas():
    data = request.get_json(silent=True) or request.form.to_dict()
    required = ("nombre", "telefono", "fecha", "hora", "personas", "tipoEvento")
    missing = [f for f in required if not data.get(f)]
    if missing:
        return jsonify({"ok": False, "missing": missing}), 400

    # TODO: enviar a email / persistir en DB / notificar por WhatsApp
    app.logger.info("Nueva reserva: %s", data)
    return jsonify({"ok": True, "message": "Reserva recibida"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
