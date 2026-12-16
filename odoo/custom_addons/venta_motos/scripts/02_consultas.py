# -*- coding: utf-8 -*-


Moto = env['venta.motos.moto']
Venta = env['venta.motos.venta']


def encabezado(numero, titulo):
    print()
    print("=" * 75)
    print(f"ACTIVIDAD {numero}: {titulo}")
    print("=" * 75)


encabezado(1, "LISTAR TODAS LAS MOTOCICLETAS")

motos = Moto.search([])

for moto in motos:
    print(
        moto.codigo,
        "|", moto.name,
        "|", moto.marca,
        "|", moto.modelo,
        "| Precio:", moto.precio,
        "| Stock:", moto.stock
    )

print("Total de motocicletas:", len(motos))


encabezado(2, "MOTOCICLETAS DE LA MARCA HONDA")

motos = Moto.search([
    ('marca', '=', 'Honda')
])

for moto in motos:
    print(moto.name, "|", moto.precio)


encabezado(3, "MOTOCICLETAS CON PRECIO MAYOR A 3000 USD")

motos = Moto.search([
    ('precio', '>', 3000)
])

for moto in motos:
    print(moto.name, "| Precio:", moto.precio)


encabezado(4, "MOTOCICLETAS DISPONIBLES")

motos = Moto.search([
    ('estado', '=', 'disponible')
])

for moto in motos:
    print(moto.codigo, "|", moto.name, "| Stock:", moto.stock)


encabezado(5, "MOTOCICLETAS CON STOCK AGOTADO")

motos = Moto.search([
    ('stock', '=', 0)
])

for moto in motos:
    print(moto.name, "| Estado:", moto.estado)


encabezado(6, "CONTAR MOTOCICLETAS")

total = Moto.search_count([])

print("Total de motocicletas registradas:", total)


encabezado(7, "ORDENAR MOTOCICLETAS POR PRECIO")

motos = Moto.search([], order='precio asc')

for moto in motos:
    print(moto.name, "| Precio:", moto.precio)


encabezado(8, "MARCAS DE MOTOCICLETAS")

marcas = Moto.search([]).mapped('marca')

for marca in sorted(set(marcas)):
    print(marca)


encabezado(9, "MOTOCICLETAS DEPORTIVAS")

motos = Moto.search([
    ('tipo', '=', 'deportiva')
])

for moto in motos:
    print(moto.name, "| Cilindrada:", moto.cilindrada)


encabezado(10, "MOTOCICLETAS DE 150 CC O MÁS")

motos = Moto.search([
    ('cilindrada', '>=', 150)
])

for moto in motos:
    print(moto.name, "| Cilindrada:", moto.cilindrada)


encabezado(11, "LISTAR TODAS LAS VENTAS")

ventas = Venta.search([], order='fecha_venta desc')

for venta in ventas:
    print(
        venta.name,
        "| Cliente:", venta.cliente,
        "| Moto:", venta.moto_id.name,
        "| Total:", venta.total,
        "| Estado:", venta.estado
    )

print("Total de ventas:", len(ventas))


encabezado(12, "VENTAS ENTREGADAS")

ventas = Venta.search([
    ('estado', '=', 'entregada')
])

for venta in ventas:
    print(venta.name, "|", venta.cliente, "| Total:", venta.total)


encabezado(13, "VENTAS PENDIENTES DE ENTREGA")

ventas = Venta.search([
    ('estado', 'in', ['borrador', 'confirmada'])
])

for venta in ventas:
    print(
        venta.name,
        "| Cliente:", venta.cliente,
        "| Estado:", venta.estado
    )


encabezado(14, "VENTAS POR TRANSFERENCIA")

ventas = Venta.search([
    ('forma_pago', '=', 'transferencia')
])

for venta in ventas:
    print(venta.name, "| Cliente:", venta.cliente, "| Total:", venta.total)


encabezado(15, "CONTAR VENTAS REGISTRADAS")

total = Venta.search_count([])

print("Total de ventas:", total)


encabezado(16, "ORDENAR VENTAS DE MAYOR A MENOR IMPORTE")

ventas = Venta.search([], order='total desc')

for venta in ventas:
    print(venta.name, "| Cliente:", venta.cliente, "| Total:", venta.total)


encabezado(17, "CALCULAR INGRESOS TOTALES")

ventas = Venta.search([
    ('estado', '!=', 'cancelada')
])

ingresos = sum(ventas.mapped('total'))

print("Ingresos totales:", round(ingresos, 2), "USD")


encabezado(18, "PROMEDIO DEL IMPORTE DE LAS VENTAS")

ventas = Venta.search([
    ('estado', '!=', 'cancelada')
])

if ventas:
    promedio = sum(ventas.mapped('total')) / len(ventas)
    print("Promedio de ventas:", round(promedio, 2), "USD")
else:
    print("No existen ventas registradas.")


encabezado(19, "VENTA DE MAYOR IMPORTE")

ventas = Venta.search([
    ('estado', '!=', 'cancelada')
], order='total desc', limit=1)

if ventas:
    venta = ventas[0]
    print("Venta:", venta.name)
    print("Cliente:", venta.cliente)
    print("Motocicleta:", venta.moto_id.name)
    print("Importe:", venta.total, "USD")
else:
    print("No existen ventas registradas.")


encabezado(20, "VENTA DE MENOR IMPORTE")

ventas = Venta.search([
    ('estado', '!=', 'cancelada')
], order='total asc', limit=1)

if ventas:
    venta = ventas[0]
    print("Venta:", venta.name)
    print("Cliente:", venta.cliente)
    print("Motocicleta:", venta.moto_id.name)
    print("Importe:", venta.total, "USD")
else:
    print("No existen ventas registradas.")


print()
print("=" * 75)
print("FINALIZACIÓN DE LAS 20 ACTIVIDADES")
print("=" * 75)

print("Motocicletas registradas:", Moto.search_count([]))
print("Ventas registradas:", Venta.search_count([]))
print("Consultas ejecutadas correctamente.")