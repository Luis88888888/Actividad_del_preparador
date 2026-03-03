import random 

nombres = ["Luis","Luisa","Maria","Marcos","Pedro","Julia","Fernando","Viviana"]
apellidos = ["Coy","Duran","Mendes","Zerpa","Sousa","Martinez","Gomez","Perez"]
cantidad_Aldeanos = [] 

class Aldeano:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
    
    def Aldeano_hecho(self):
        cantidad_Aldeanos.append([self.nombre, self.apellido, self.edad])
    
    def Ver_aldeano(self):
        return f"Nombre:{self.nombre} apellido: {self.apellido} edad: {self.edad}"

class Almacen:
    def __init__(self):
        self.__inventario = {
            "Trigo": 0, "Pan": 0, "Madera": 0, "Piedra": 0,
            "Hierro": 0, "Oro": 0, "Monedas": 100
        }

    def Agregar_recursos(self, recurso, cantidad):
        if recurso in self.__inventario:
            self.__inventario[recurso] += cantidad

    def consumir_recursos(self, recursos_pedidos):
        for k, v in recursos_pedidos.items():
            if self.__inventario.get(k, 0) < v:
                return False
        
        for k, v in recursos_pedidos.items():
            self.__inventario[k] -= v
        return True

    def mostrar_inventario(self):
        return self.__inventario

class Edificio:
    def __init__(self, nombre, costo_base):
        self.nombre = nombre
        self.nivel = 1
        self.costo_base = costo_base

    def mejorar(self, almacen):
        costo = self.costo_base * (self.nivel * 1.5)
        if almacen.consumir_recursos({"Monedas": int(costo)}):
            self.nivel += 1
            return True
        return False

class Casa(Edificio):
    def __init__(self):
        super().__init__("Casa", 50)
    
    def capacidad_max(self):
        return 5 + (self.nivel * 2)

class EdificioTrabajo(Edificio):
    def __init__(self, nombre, produce, coste_prod, tiempo):
        super().__init__(nombre, 40)
        self.produce = produce
        self.coste_prod = coste_prod
        self.tiempo_necesario = tiempo
        self.progreso = 0
        self.lista_activos = []
        self.lista_espera = []

    def producir(self, almacen):
        if not self.lista_activos:
            if self.lista_espera:
                self.lista_activos.extend(self.lista_espera)
                self.lista_espera = []
            return

        if self.progreso == 0:
            if not almacen.consumir_recursos(self.coste_prod):
                print(f"Error: {self.nombre} no tiene materiales")
                return

        self.progreso += 1

        if self.progreso >= self.tiempo_necesario:
            cantidad = len(self.lista_activos) * self.nivel
            almacen.Agregar_recursos(self.produce, cantidad)
            self.progreso = 0
            if self.lista_espera:
                self.lista_activos.extend(self.lista_espera)
                self.lista_espera = []

class Asentamiento:
    def __init__(self):
        self.almacen = Almacen()
        self.casas = []
        self.trabajos = []
        self.poblacion = []

    def reclutar(self):
        n = nombres[random.randint(0,7)]
        a = apellidos[random.randint(0,7)]
        e = random.randint(18,39)
        nuevo = Aldeano(n, a, e)
        self.poblacion.append(nuevo)
        return nuevo

    def asignar_aldeano(self, aldeano, edificio):
        edificio.lista_espera.append(aldeano)

    def quitar_aldeano(self, aldeano, edificio):
        if aldeano in edificio.lista_activos:
            edificio.lista_activos.remove(aldeano)
            edificio.progreso = 0 
        elif aldeano in edificio.lista_espera:
            edificio.lista_espera.remove(aldeano)

    def avanzar_turno(self):
        for e in self.trabajos:
            e.producir(self.almacen)
        print(f"Inventario actual: {self.almacen.mostrar_inventario()}")

engine = Asentamiento()
granja = EdificioTrabajo("Granja", "Trigo", {}, 1)
panaderia = EdificioTrabajo("Panaderia", "Pan", {"Trigo": 2}, 1)

engine.trabajos.append(granja)
engine.trabajos.append(panaderia)

sujeto1 = engine.reclutar()
engine.asignar_aldeano(sujeto1, granja)

for i in range(5):
    engine.avanzar_turno()