import re
from decimal import Decimal
from urllib.parse import parse_qs, urlsplit

from http_comun import ServicioHTTP, servir


class Procesador(ServicioHTTP):
    def do_GET(self):
        ruta = urlsplit(self.path)
        if ruta.path == "/salud":
            self.json(200, {"estado": "disponible"})
            return
        if ruta.path != "/subtotal":
            self.json(404, {"error": "Ruta desconocida"})
            return
        datos = parse_qs(ruta.query, keep_blank_values=True)
        cantidades = datos.get("cantidad", [])
        precios = datos.get("precio", [])
        if len(cantidades) != 1 or len(precios) != 1:
            self.json(400, {"error": "Envíe una cantidad y un precio"})
            return
        cantidad, precio = cantidades[0], precios[0]
        if not re.fullmatch(r"[1-9][0-9]{0,5}", cantidad):
            self.json(400, {"error": "La cantidad debe ser un entero entre 1 y 999999"})
            return
        if not re.fullmatch(r"[0-9]{1,7}(\.[0-9]{1,2})?", precio):
            self.json(400, {"error": "Precio inválido. Use hasta 7 enteros y 2 decimales"})
            return
        subtotal = int(cantidad) * Decimal(precio)
        self.responder(200, f'{{"subtotal": {subtotal:f}}}'.encode("ascii"))


if __name__ == "__main__":
    servir(8001, Procesador)
