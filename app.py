# Importaciones
from flask import Flask, request, jsonify

#Crear Apicacion Flask
app = Flask(__name__)

#Ruta Principal
@app.route('/')
def home():
    return "Bienvenido al Sistema de Productos"

caracteristicas = [
    {'aplicacion':'Gestion de productos','version':1.0,'autor':'Carla Perez'}
]

#productos

productos = [
    {'id':1,'nombre':'Laptop','precio':5500},
    {'id':2,'nombre':'Mouse','precio':150},
    {'id':3,'nombre':'Teclado','precio':250}
]
#GET = obtner las caracteristicas

#ruta crud
@app.route("/acerca",methods=['GET'])
def listar_caracteristicas():
    return jsonify(caracteristicas)

#GET = obtner los productos
#Lista de productos inicial
@app.route("/productos",methods=['GET'])
def listar_productos():
    return jsonify(productos)

#productos/<int:id> busca producto por id y dvuelve el producto
@app.route("/productos/<int:producto_id>")
def obtener_producto(producto_id):
    producto=None
    for p in productos:
        if p['id'] == producto_id:
            producto = p
            break
    if producto:
            return jsonify(producto)
    return jsonify({"error":"Producto no encontrado"}),404

#POST = Crear un producto
@app.route("/productos", methods=['POST'])
def crear_producto():
     nuevo_producto ={
          'id':len(productos)+1,
          'nombre':request.json.get('nombre',''),
          'precio':request.json.get('precio','')
     }
     productos.append(nuevo_producto)
     return jsonify({"mensaje":"producto creado existosamente",
                     "producto":nuevo_producto
                     }),201
#borrar
@app.route('/productos/<int:producto_id>', methods=['DELETE'])
def eliminar_producto(producto_id):
    global productos
    productos = [ p for p in productos if p['id']!=producto_id]
    return jsonify({'mensaje':'Producto eliminada'}),200




#Ejecutar la aplicacion
if __name__ == '__main__':
    app.run(debug=True)
