# Tarea 3 - Uso de Git y Git Flow

Proyecto CRUD de productos desarrollado para la asignatura Programación III, aplicando la metodología Git Flow con ramas, pull requests y control de versiones.

## Descripción

Aplicación web sencilla construida con Flask que permite gestionar un catálogo de productos (crear, listar, actualizar y eliminar), utilizando MySQL como base de datos.

## Funcionalidades

- Listar productos.
- Registrar productos.
- Editar productos.
- Eliminar productos mediante una solicitud POST con confirmación previa.
- Validar nombre, precio, cantidad y categoría.
- Mostrar mensajes claros de éxito y de error.
- Conectarse a MySQL mediante variables de entorno.

## Tecnologías utilizadas

- Python
- Flask
- MySQL 8
- mysql-connector-python
- python-dotenv
- HTML y CSS

## Requisitos previos

- Python 3.10 o superior instalado.
- MySQL 8 instalado y en ejecución.
- Un cliente de MySQL (por ejemplo, MySQL Workbench).

## Instalación

1. Clonar el repositorio:

   ```
   git clone https://github.com/DmeshellHeredia/Tarea-3-Uso-de-Git-y-Git-Flow.git
   ```

2. Crear un entorno virtual:

   ```
   python -m venv venv
   ```

3. Activar el entorno virtual:

   En Windows:
   ```
   venv\Scripts\activate
   ```

   En Linux o Mac:
   ```
   source venv/bin/activate
   ```

4. Instalar las dependencias:

   ```
   pip install -r requirements.txt
   ```

## Configuración del entorno

1. Copiar el archivo de referencia:

   ```
   copy .env.example .env
   ```

2. Editar el archivo `.env` y colocar la contraseña real de MySQL en la variable `MYSQL_PASSWORD`.

El archivo `.env` no debe subirse al repositorio.

## Creación de la base de datos

1. Abrir MySQL Workbench y conectarse a la instancia local.
2. Abrir el archivo `database/schema.sql`.
3. Ejecutar el script completo.
4. Verificar que aparezca la base de datos `tarea_git_flow` y la tabla `productos`.

## Ejecución de la aplicación

```
python app.py
```

La aplicación estará disponible en:

```
http://127.0.0.1:5000
```

## Estructura del proyecto

```
Tarea-3-Uso-de-Git-y-Git-Flow/
├── app.py
├── config.py
├── database.py
├── validators.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── database/
│   └── schema.sql
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── productos.html
│   ├── productos_nuevo.html
│   ├── productos_editar.html
│   ├── 404.html
│   └── 500.html
└── static/
    └── css/
        └── styles.css
```

## Flujo de trabajo con Git Flow

Este proyecto se desarrolló aplicando la metodología Git Flow, con las siguientes ramas principales:

- `main`: contiene la versión final del proyecto.
- `dev`: integra el desarrollo de las funcionalidades.
- `qa`: contiene la versión destinada a comprobación previa a producción.

Cada funcionalidad se desarrolló en una rama independiente, ya completada e integrada:

- `feature/list-products`
- `feature/create-product`
- `feature/update-product`
- `feature/delete-product`
- `feature/product-validation`

## Pull Requests

Cada una de las cinco ramas funcionales fue integrada mediante Pull Requests hacia `dev`, `qa` y `main`.