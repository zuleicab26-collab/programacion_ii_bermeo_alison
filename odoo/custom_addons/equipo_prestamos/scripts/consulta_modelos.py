#Inicia de modelo 
Equipo = env['equipo.prestamos.equipo']
Prestamo = env['equipo.prestamos.prestamo']
Etiqueta = env['equipo.prestamos.etiqueta']

#recuperar datos de la base de datos
equipos = Equipo.search([])
etiquetas = Etiqueta.search([])

#imprimir ids
equipos
etiquetas.ids

#ver lista de un campo especifico 
etiquetas.mapped('name')

#tamaño de un arreglo de modelos 
len(equipos)
len(etiquetas)

#filtrar datos de base de datos 
equipos.filtered(lambda e: e.estado == 'disponible')

#ordenar por un campo?
equipos.sorted(key=lambda e: (e.categoria, e.name))

#borrar cache de shell
# env.cr.rollback()  # Descartaría los cambios pendientes de la transacción.

#volver a montar los modelos y consultar la base de datos
env.invalidate_all()

#------------------------------------------------------------------#
#Teoria de conjuntos
a =Equipo.browse([1,2,3])
b =Equipo.browse([2,3])


#union
a | b
#interseccion 
a & b
#diferencia
a - b

#-------------------------------------------------------------------#

#recorrer un recordset
for prestamo in Prestamo.search([]):
    print('Préstamo equipo:', prestamo.equipo_id.name)



prestamos = Prestamo.search([])
for prestamo in prestamos:
    print('Nombre del equipo:', prestamo.equipo_id.name)
    if prestamo.equipo_id.marca_id:
        print('Marca:', prestamo.equipo_id.marca_id.name)

#--------------------------------------------------------------------#

#Contexto usuario 
env.user.name

#Consulta de grupos de usuario 
env.ref('base.group_user')

#Consulta de contexto
env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}

#sudo - privilegios 
Prestamo.sudo().search_count([])

#Consultas 
Equipo.search([('estado','=','disponible')])

Equipo.search([('estado', '=', 'disponible'),('name', '=','nueva laptop')])


#
Equipo.search([], order='name desc', limit=2, offset=0)


#
for equipo in equipos:
     print("Equipo nombre", equipo.name)
     print("Equipo codigo", equipo.codigo)
 
# Resultado anterior:
# Equipo nombre LAPTOP ALI
# Equipo codigo EQ-003
# Equipo nombre IMPRESORA INYECCIÒN DE TINTA
# Equipo codigo EQ-001
# Equipo nombre MONITOR LG 32 PULGADAS
# Equipo codigo EQ-002



for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print("nombre equipo:",equipo.name)
 
# Resultado anterior:
# nombre equipo: SILLA GAMER
# nombre equipo: MONITOR LG 32 PULGADAS
# nombre equipo: LAPTOP ALI
# nombre equipo: IMPRESORA INYECCIÒN DE TINTA



contar_equipos = Equipo.search_count([])
print("cantidad equipos", contar_equipos)
# Resultado anterior: cantidad equipos 4



cantidad_equipos_disponibles = Equipo.search_count([('estado','=','disponible')])
print("cantidad de equipos disponibles:", cantidad_equipos_disponibles)
# Resultado anterior: cantidad de equipos disponibles: 0


cantidad_equipos_mantenimiento = Equipo.search_count([
    ('estado', '=', 'mantenimiento'),
])
print('Cantidad de equipos en mantenimiento:', cantidad_equipos_mantenimiento)
# Resultado anterior: 0



Equipo.search_count([('estado', '=', 'disponible')])
Equipo.search_count([('estado', '!=', 'disponible')])
Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])

equipos = Equipo.search_count([('name', 'like', 'ALISON')])
equipos

equipos = Equipo.search([
    ('estado', 'not in', ['disponible', 'mantenimiento']),
])
equipos

Equipo.search_count([('name', 'not like', 'ALISON')])
Equipo.search_count([('estado', '=', 'disponible')])
Equipo.search_count([('estado', '!=', 'disponible')])
Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])

Equipo.search_count([('id', '>=', 3)])
Equipo.search_count([('id', '>', 3)])
Equipo.search_count([('id', '<=', 3)])
Equipo.search_count([('id', '<', 3)])

equipos = Equipo.search([
    '|',
    ('estado', '=', 'disponible'),
    ('categoria', '=', 'otro'),
])
equipos

equipos = Equipo.search([
    '|',
    ('estado', '=', 'disponible'),
    ('categoria', '=', 'laptop'),
])
equipos


def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return Equipo.search(filtro)


dominio_equipos('laptop')
equipos = dominio_equipos('laptop', True)
for equipo in equipos:
    print('Nombre equipo:', equipo.name)


#_____________________________________________________________________#
# Consultas del modelo de motocicletas
Moto = env['equipo.prestamos.moto']

# Contexto de usuario
env.user.name
env.ref('base.group_user')
env.context

# Conteo con privilegios elevados
Moto.sudo().search_count([])

# Búsquedas por campos existentes en el modelo
Moto.search([('marca', '=', 'Yamaha')])
Moto.search([('marca', '=', 'Yamaha'), ('modelo', '=', 'XTZ 125E')])

# Recorrer e imprimir motos
for moto in Moto.search([]):
    print('Marca:', moto.marca)
    print('Modelo:', moto.modelo)
    print('Cilindrada:', moto.cilindrada)
    print('Precio:', moto.precio)

# Filtrar y contar por cilindrada
Moto.search([('cilindrada', 'in', ['125cc', '150cc'])])
Moto.search_count([('cilindrada', 'in', ['125cc', '150cc'])])
Moto.search_count([('cilindrada', 'not in', ['125cc', '150cc'])])

# Búsquedas de texto
Moto.search_count([('modelo', 'like', 'xtz')])
Moto.search_count([('modelo', 'like', 'XTZ')])
Moto.search_count([('modelo', 'ilike', 'xtz')])
Moto.search_count([('modelo', 'not ilike', 'xtz')])
Moto.search_count([('modelo', 'not like', 'xtz')])

# Comparaciones por identificador
Moto.search_count([('id', '>=', 3)])
Moto.search_count([('id', '<=', 3)])
Moto.search_count([('id', '<', 3)])
Moto.search_count([('id', '>', 3)])

# Dominio OR: marca Yamaha o modelo que contenga "scooter"
Moto.search([
    '|',
    ('marca', '=', 'Yamaha'),
    ('modelo', 'ilike', 'scooter'),
])

# Función para construir un dominio de búsqueda
def dominio_motos(marca=None, cilindrada=None):
    dominio = []
    if marca:
        dominio.append(('marca', 'ilike', marca))
    if cilindrada:
        dominio.append(('cilindrada', '=', cilindrada))
    return Moto.search(dominio)

# Ejemplos de cambios en la base de datos; ejecútalos manualmente si los necesitas.
# Moto.create([
#     {'marca': 'Honda', 'modelo': 'CB 125F', 'cilindrada': '125cc', 'precio': '2500'},
#     {'marca': 'Suzuki', 'modelo': 'GN 125', 'cilindrada': '125cc', 'precio': '2200'},
# ])
#
# moto = Moto.search([
#     ('marca', '=', 'Honda'),
#     ('modelo', '=', 'CB 125F'),
# ], limit=1)
# if moto:
#     moto.write({'precio': '2600'})
#
# moto = Moto.search([
#     ('marca', '=', 'Suzuki'),
#     ('modelo', '=', 'GN 125'),
# ], limit=1)
# if moto:
#     moto.unlink()
#
# env.cr.commit()

# Buscar y leer campos seleccionados
Moto.search_read(
    [('cilindrada', '=', '125cc')],
    ['marca', 'modelo', 'cilindrada', 'precio'],
)

# Contar motos agrupadas por marca
Moto._read_group(
    domain=[],
    groupby=['marca'],
    aggregates=['id:count'],
)

# El modelo moto no tiene estado, categoría ni relaciones con etiquetas
# o préstamos; esos filtros y Command.create no aplican a este modelo.
