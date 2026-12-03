# Examen Intericlo

**David Larriva · Sistemas Distribuidos**

## flujo
El cliente envia cantidad y precio a entrada por el puerto 8080 la eentrada consulta por
HTTP a procesador:8001/subtotal el procesador multiplica los valores con decimal y devuelve el subtotal en JSON 
Entrada pasa esa respuesta al cliente


## Ejecutar 
Con docker compose. El puerto 8080 del equipo debe estar libre.




#### Para inicializar TODO 

docker compose up -d –build

#### para ejecutar solamente la entrada o el procesador

entrada 
docker compose -f 'compose.yaml' up -d --build 'entrada'

docker compose -f 'compose.yaml' up -d --build 'procesador'



La respuesta esperada es HTTP 200 con subtotal 12





## Intercambio 


docker compose logs entrada procesador
docker compose down


Los registros muestran el GET a /pedido en entrada y el GET a /subtotal en ell procesador

