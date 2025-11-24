import random

ubicaciones = [
    "av. universitaria 1800 – san miguel",
    "av. la marina 2500 – pueblo libre",
    "av. arequipa 4200 – miraflores",
    "av. javier prado este 5600 – la molina",
    "av. abancay 300 – cercado de lima",
    "jr. cusco 420 – cercado de lima",
    "jr. de la union 1040 – centro de lima",
    "av. proceres de la independencia 1500 – san juan de lurigancho",
    "av. angamos oeste 900 – surquillo",
    "av. tomas valle 1200 – san martin de porres"
]

class usuario:
    def __init__(self, nombre, rol):
        self.nombre = nombre
        self.rol = rol

class instalacion:
    def __init__(self, direccion, tecnico, estado="pendiente"):
        self.direccion = direccion
        self.tecnico = tecnico
        self.estado = estado

class incidencia:
    def __init__(self, area, descripcion, responsable, estado="abierta"):
        self.area = area
        self.descripcion = descripcion
        self.responsable = responsable
        self.estado = estado

class material:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

usuarios = [
    usuario("sebastian", "jefe"),
    usuario("carlos", "supervisor"),
    usuario("juan", "tecnico"),
    usuario("maria", "fulfillment")
]

instalaciones = []
incidencias = []

inventario = [
    material("antena 5g", 5),
    material("router", 3)
]

def login():
    print("\ninicio de sesion")
    nombre = input("usuario: ")
    for u in usuarios:
        if u.nombre == nombre.lower():
            print(f"bienvenido {u.nombre}, rol: {u.rol}")
            return u
    print("usuario no encontrado")
    return login()

def mostrar_inventario():
    print("\ninventario")
    for m in inventario:
        print(f"{m.nombre}: {m.stock}")

def registrar_instalacion(tecnico):
    print("\nregistro de instalacion")
    direccion = random.choice(ubicaciones)

    for ins in instalaciones:
        if ins.direccion == direccion:
            print(f"error: ya existe una instalacion en {direccion}")
            return

    router = next(x for x in inventario if x.nombre == "router")
    antena = next(x for x in inventario if x.nombre == "antena 5g")

    if router.stock <= 0 or antena.stock <= 0:
        print("error: no hay materiales suficientes")
        return

    router.stock -= 1
    antena.stock -= 1

    nueva = instalacion(direccion, tecnico.nombre, "completada")
    instalaciones.append(nueva)

    print("instalacion registrada")
    print(f"direccion: {direccion}")
    print(f"tecnico: {tecnico.nombre}")

def consultar_instalaciones():
    print("\nestado de instalaciones")
    if not instalaciones:
        print("no hay instalaciones")
        return
    for i, ins in enumerate(instalaciones, start=1):
        print(f"[{i}] {ins.direccion} – {ins.estado} – tecnico: {ins.tecnico}")

def registrar_incidencia(usuario):
    print("\nregistro de incidencia")
    area = input("area: ")
    descripcion = input("descripcion: ")
    nueva = incidencia(area, descripcion, usuario.nombre)
    incidencias.append(nueva)
    print("incidencia registrada")

def dashboard():
    print("\ndashboard")
    print(f"instalaciones: {len(instalaciones)}")
    print(f"incidencias: {len(incidencias)}")

def menu(usuario):
    while True:
        print("\nmenu principal")
        print("1. registrar instalacion (tecnico)")
        print("2. consultar instalaciones")
        print("3. registrar incidencia")
        print("4. ver inventario (fulfillment y jefe)")
        print("5. dashboard (supervisor y jefe)")
        print("6. salir")

        opcion = input("opcion: ")

        if opcion == "1" and usuario.rol == "tecnico":
            registrar_instalacion(usuario)
        elif opcion == "2":
            consultar_instalaciones()
        elif opcion == "3":
            registrar_incidencia(usuario)
        elif opcion == "4" and usuario.rol in ["fulfillment", "jefe"]:
            mostrar_inventario()
        elif opcion == "5" and usuario.rol in ["supervisor", "jefe"]:
            dashboard()
        elif opcion == "6":
            print("saliendo...")
            break
        else:
            print("no tienes permisos")

usuario_actual = login()
menu(usuario_actual)
