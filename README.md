# Programación II

Repositorio de Alison Bermeo para ejercicios y proyectos de la asignatura
Programación II.

## Tecnologías

- **Python:** ejercicios y prácticas del curso.
- **Django:** proyectos web, incluida la aplicación de biblioteca.
- **Odoo:** entorno de desarrollo y módulo personalizado de préstamos.

## Estructura

```text
.
├── python/                         # Ejercicios de Python
├── django/
│   ├── biblioteca-app/             # Proyecto de biblioteca
│   ├── taskflow/
│   ├── tasks/
│   ├── manage.py
│   └── requirements.txt
└── odoo/
    └── custom_addons/
        ├── equipo_prestamos/       # Incluye el modelo Cliente
        └── notas.txt
```

Los archivos y datos existentes de `django/biblioteca-app` y el modelo
`Cliente` del módulo `equipo_prestamos` se mantienen.
El servidor Odoo y su entorno local se conservan fuera del repositorio en
`/home/alumnos/odoo19-dev/`.
