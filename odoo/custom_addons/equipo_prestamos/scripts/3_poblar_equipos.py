# -*- coding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
Categoria = env['equipo.prestamos.categoria']

EQUIPOS = [
    {'codigo': 'EQ-010', 'name': 'Monitor de 24 pulgadas', 'categoria': 'Monitor', 'estado': 'disponible'},
    {'codigo': 'EQ-011', 'name': 'Impresora láser color', 'categoria': 'Impresora', 'estado': 'disponible'},
    {'codigo': 'EQ-012', 'name': 'Proyector', 'categoria': 'Proyector', 'estado': 'mantenimiento'},
    {'codigo': 'EQ-013', 'name': 'Teclado', 'categoria': 'Teclado', 'estado': 'disponible'},
    {'codigo': 'EQ-014', 'name': 'Mouse', 'categoria': 'Mouse', 'estado': 'disponible'},
]

creados = 0

for datos_equipo in EQUIPOS:
    existente = Equipo.search([('codigo', '=', datos_equipo['codigo'])], limit=1)

    if not existente:
        categoria = Categoria.search([('name', '=', datos_equipo['categoria'])], limit=1)
        if not categoria:
            categoria = Categoria.create({'name': datos_equipo['categoria']})

        valores = {
            'codigo': datos_equipo['codigo'],
            'name': datos_equipo['name'],
            'categoria_id': categoria.id,
            'estado': datos_equipo['estado'],
        }

        nuevo_equipo = Equipo.create(valores)
        creados += 1
        print(f"{nuevo_equipo.codigo}: creado")
    else:
        print(f"{existente.codigo}: ya existe")

env.cr.commit()

total = Equipo.search_count([])
print(f"\n{creados} equipos nuevos.")
print(f"Total en la base de datos: {total}")