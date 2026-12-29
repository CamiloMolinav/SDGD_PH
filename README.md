# SDGD PH

Sistema de gestión documental de propiedad horizontal. Es un programa de escritorio hecho 100% en Python que organiza la información de un conjunto residencial: usuarios, apartamentos, pagos, parqueaderos, solicitudes y paquetes.

Proyecto académico de Programación Orientada a Objetos.
Autores: 
-Brayan Camilo Molina Vera.
-diana carolina fontecha.


## Qué permite hacer

Cada persona inicia sesión y ve solo las opciones de su rol:

| Rol | Qué puede hacer |
|---|---|
| Administrador | Registrar, bloquear y retirar personas, enviar y responder solicitudes, asignar y quitar parqueaderos, registrar cargos, registrar y entregar paquetes |
| Propietario | Enviar y revisar solicitudes, registrar el pago de la administración, consultar su saldo, su apartamento y su historial |
| Arrendatario | Enviar solicitudes, consultar su apartamento y su historial |
| Invitado | Consultar su parqueadero |

## Requisitos

- Python 3.10 o superior: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads

No hay que instalar librerías adicionales. El programa usa solo las que vienen con Python: `tkinter`, `json`, `hashlib`, `abc`, `typing`, `datetime`, `os` y `sys`.

En Windows, Tkinter se instala junto con Python. En Ubuntu o Debian puede hacer falta este comando:

```bash
sudo apt install python3-tk
```

## Cómo ejecutarlo

1. Clona el repositorio:

   ```bash
   git clone https://github.com/CamiloMolinav/SDGD_PH.git
   ```

2. Entra a la carpeta:

   ```bash
   cd SDGD_PH
   ```

3. Ejecuta el programa:

   ```bash
   python app/main.py
   ```

   En Linux o macOS usa `python3 app/main.py`.

## Usuarios de prueba

Son personas inventadas. El propietario, el arrendatario y el invitado pertenecen al apartamento T1-101:

| Rol | Usuario | Clave |
|---|---|---|
| Administrador | 1001 | admin123 |
| Propietario | 1002 | ana123 |
| Arrendatario | 1003 | luis123 |
| Invitado | 1004 | sara123 |

## Sin instalar Python

En Windows también se puede abrir `ejecutable/SDGD_PH.exe` con doble clic. Usa los datos de `ejecutable/datos/datos.json`.

## Estructura del proyecto

```text
SDGD_PH/
├── app/
│   ├── main.py             Abre el programa
│   ├── crear_datos.py      Crea de nuevo los datos de prueba
│   ├── clases/             Usuarios, apartamentos, pagos, parqueaderos,
│   │                       solicitudes, paquetes y excepciones
│   ├── datos/
│   │   ├── almacenamiento.py   Lee y guarda el archivo JSON
│   │   ├── conjunto.py         Convierte los datos en objetos
│   │   └── datos.json          Base de datos del programa
│   └── ventanas/           Inicio de sesión, menú y formularios
├── diagramas/              Diagramas UML
├── ejecutable/             Programa listo para Windows
└── README.md
```

## Base de datos

El programa no se conecta a ninguna base de datos SQL, por eso el repositorio no trae scripts `.sql`. Toda la información se lee y se guarda en `app/datos/datos.json`.

Se escogió un archivo JSON por dos razones:

- **Menos tiempo de desarrollo:** con SQL habría que crear y relacionar varias tablas, como usuarios, apartamentos, pagos, solicitudes y paquetes.
- **Conserva la jerarquía:** todo lo que pertenece a un apartamento queda junto, dentro de su clave de torre y número.

Así se ve el apartamento 101 de la torre 1:

```json
{
  "T1-101": {
    "propietario": "Ana Pérez",
    "arrendatario": "Luis Gómez",
    "parqueadero": 15,
    "estado_financiero": {
      "cuotas": 0,
      "cargos_parqueadero": 0,
      "multas": 0
    },
    "solicitudes": [],
    "paquetes": [
      {
        "descripcion": "Caja pequeña",
        "fecha_llegada": "2026-12-19T17:03:07",
        "entregado": false
      }
    ]
  }
}
```

Los datos son inventados. Las claves de los usuarios se guardan convertidas con hash, no como se escriben.

Para volver a los datos iniciales después de hacer pruebas (esto borra los cambios que hayas guardado):

```bash
python app/crear_datos.py
```

## Problemas comunes

| Problema | Solución |
|---|---|
| `python` no se reconoce como comando | Instala Python de nuevo y marca la opción "Add Python to PATH" |
| `No module named 'tkinter'` | En Ubuntu o Debian, instala `python3-tk` |
| "El archivo de datos está dañado." | Crea de nuevo los datos de prueba con el comando de la sección anterior |
