import os

from clases.administrador import Administrador
from clases.apartamento import Apartamento
from clases.paquete import Paquete
from clases.roles import Arrendatario, Invitado, Propietario
from clases.usuario import Usuario
from datos.almacenamiento import AlmacenamientoJSON
from datos.conjunto import Conjunto


# Creamos los datos de prueba para el conjunto y los guardamos en un archivo JSON.

ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "datos", "datos.json")
almacenamiento = AlmacenamientoJSON(ruta)
almacenamiento.guardar({})
conjunto = Conjunto(almacenamiento)

# Creamos un apartamento y le asignamos un paquete, luego lo agregamos al conjunto.
apto = Apartamento("1", "101")
apto.paquetes.append(Paquete("Caja pequeña"))
conjunto.parqueaderos[15].asignar(apto)
conjunto.apartamentos["T1-101"] = apto
conjunto.apartamentos["T1-102"] = Apartamento("1", "102")

# Creamos algunos usuarios de prueba y los registramos en el conjunto.
clave = Usuario.proteger_clave
admin = Administrador("1001", "Marta Ruiz", "3000000001", clave("admin123"))
ana = Propietario("1002", "Ana Pérez", "3000000002",
                  clave("ana123"), "T1-101")
luis = Arrendatario("1003", "Luis Gómez", "3000000003",
                    clave("luis123"), "T1-101")
visita = Invitado("1004", "Sara Díaz", "3000000004",
                  clave("sara123"), "T1-101")

# Registramos los usuarios en el conjunto.
admin.registrar_usuario(conjunto.usuarios, admin)
for persona in (ana, luis, visita):
    admin.registrar_usuario(conjunto.usuarios, persona, apto)

# Guardamos los datos de prueba en el archivo JSON.
conjunto.guardar()
print("Datos de prueba creados en", ruta)