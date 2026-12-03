import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class ServicioHTTP(BaseHTTPRequestHandler):
    def responder(self, estado, cuerpo):
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def json(self, estado, datos):
        self.responder(estado, json.dumps(datos, ensure_ascii=False).encode("utf-8"))


def servir(puerto, servicio):
    with ThreadingHTTPServer(("0.0.0.0", puerto), servicio) as servidor:
        servidor.serve_forever()
