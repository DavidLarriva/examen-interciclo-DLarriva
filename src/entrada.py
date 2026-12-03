import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import urlopen

from http_comun import ServicioHTTP, servir


class Entrada(ServicioHTTP):
    def do_GET(self):
        ruta = urlsplit(self.path)
        if ruta.path != "/pedido":
            self.json(404, {"error": "Use /pedido?cantidad=3&precio=4"})
            return
        destino = os.environ.get("PROCESADOR_URL", "http://procesador:8001")
        try:
            with urlopen(f"{destino}/subtotal?{ruta.query}", timeout=4) as respuesta:
                self.responder(respuesta.status, respuesta.read())
        except HTTPError as error:
            with error:
                self.responder(error.code, error.read())
        except (URLError, TimeoutError, ConnectionError):
            self.json(502, {"error": "Procesador no disponible"})


if __name__ == "__main__":
    servir(8080, Entrada)
