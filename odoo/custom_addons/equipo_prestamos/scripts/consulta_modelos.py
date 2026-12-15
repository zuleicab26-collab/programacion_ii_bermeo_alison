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


#--------------------------CLASE F--------------------------------------#
#clase 12-09-2026
# Contexto usuario
env.user.name

# Consulta de grupos de Usuarios
env.ref("base.group_user")

# Consulta de contexto
env.context
{"lang": "en_US", "tz": "Europe/Brussels", "uid": 1}

# sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

#Consultas
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '=', 'disponible'),('name', '=','nueva laptop')])


for equipo in env['equipo.prestamos.equipo'].search([]):
    print("Equipo nombre", equipo.name)
    print("Equipo codigo", equipo.codigo)

Equipo nombre HP
Equipo codigo 1234
Equipo nombre SILLA GAMER ROSA
Equipo codigo 12334
Equipo nombre MONITOR 24
Equipo codigo 3435
Equipo nombre IMPRESORA LASER
Equipo codigo INV01
Equipo nombre IMPRESORA INYECCION DE TINTA
Equipo codigo INV02

>>> Equipo.search([('estado', "in",['disponible', 'mantenimiento'])])
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> equipos=Equipo.search([('estado', "in",['disponible', 'mantenimiento'])])
>>> equipos
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> equipos=Equipo.search_count([('estado', "in",['disponible', 'mantenimiento'])])
>>> equipos
5

>>> equipos=Equipo.search_count([('estado', "not in",['disponible', 'mantenimiento'])])
>>> equipos
0


>>> equipos=Equipo.search_count([('name', 'like', 'moni')])
>>> equipos
0
>>> equipos=Equipo.search_count([('name', 'like', 'MONI')])
>>> equipos
1
>>> equipos=Equipo.search_count([('name', 'ilike', 'moni')])
>>> equipos
1
>>> 

>>> equipos=Equipo.search_count([('name', 'not ilike', 'moni')])
>>> equipos
4
>>> equipos=Equipo.search_count([('name', 'not like', 'moni')])
>>> equipos
5
>>> 


>>> equipos=Equipo.search_count([('id', '>=', 3)])
>>> equipos
4
>>> equipos=Equipo.search_count([('id', '<=', 3)])
>>> equipos
2
>>> 


>>> equipos=Equipo.search_count([('id', '<', 3)])
>>> equipos
1
>>> equipos=Equipo.search_count([('id', '>', 3)])
>>> equipos
3
>>> 

>>> equipos=Equipo.search_count([('|', '>', 3)])



env['equipo.prestamos.equipo'].search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'Impresora')])
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> env['equipo.prestamos.equipo'].search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> 

>>> equipos=Equipo.search([('estado','=','disponible'),'|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> 

def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)



Etiqueta.create([{'name':'Equipo de oficina', 'codigo': 'eq011', 'descripcion': 'descripcion equipos de oficina'}, {'name': 'Mesas de oficina', 'codigo': 'mesas', 'descripcion': 'mesas para la UTE'}])


env.cr.commit() #para guardar los cambios en la base de datos

Mascota.search([('codigo','=', 'm-005')]).write({'estado':'no_atendido'})

Etiqueta.create([{
        'name':'Monitor HP',
        'codigo': 'mon021',
        'descripcion': 'monitor',
        'prestamos_ids': [
            Command.create({'solicitante_id': 3, 'fecha_prestamo': '2024-06-01'}),
            Command.create({'solicitante_id': 4, 'fecha_prestamo': '2024-06-05'})
        ]
    }
    ])


etiqueta_para_eliminar=Etiqueta.browse(6)
etiqueta_para_eliminar.unlink() #eliminar registro de la base de datos
Equipo.search_read([('estado', '=', 'disponible')], ['name', 'codigo', 'categoria']) #para buscar y leer registros de la base de datos, devuelve una lista de diccionarios con los campos especificados



env['equipo.prestamos.prestamo']._read_group(domain=[],groupby=['estado'],aggregates=['id:count'])

#------------------------------------MI PROYECTO-----------------------------------#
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

#---------------------------------------------------------------------------------------------------#


[(res.partner(47,), datetime.date(2026, 12, 1), 1)]
>>> resultado = env['equipo.prestamos.prestamo']._read_group(    domain=[('estado', '!=', 'devuelto')],    groupby=['solicitante_id', 'fecha_prestamo:month'],    aggregates=['id:count'])
>>> resultado
[(res.partner(47,), datetime.date(2026, 12, 1), 1)]
>>> 


>>> contador = env['equipo.prestamos.prestamo']._read_group(
...     domain=[('estado', '!=', 'devuelto')],
...     groupby=['solicitante_id', 'fecha_prestamo:month'],
...     aggregates=['id:count'],
... )
>>> contador
[(res.partner(47,), datetime.date(2026, 12, 1), 1)]





Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:min','dias_atraso:min'])



Prestamo = env['equipo.prestamos.prestamo']
Prestamo._read_group(domain=[], groupby=[], aggregates=['id:count'])


#-------------------------------------------------------------------------------------------------#

>>> Prestamo._read_group(
...     domain=[('estado', '!=', 'devuelto')],
...     groupby=['solicitante_id', 'fecha_prestamo:month'],
...     aggregates=['id:count'],
... )
[(res.partner(1,), datetime.date(2026, 12, 1), 1), (res.partner(2,), datetime.date(2026, 12, 1), 1), (res.partner(6,), datetime.date(2026, 12, 1), 1)]
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:sum'],
... )
[(0,)]
>>> 
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:avg'],
... )
[(0.0,)]
>>> 
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:min'],
... )
[(0,)]
>>> 
>>> Prestamo._read_group(
...     domain=[],
...     groupby=[],
...     aggregates=['dias_atraso:max'],
... )
[(0,)]
>>>


#_-------------------------------------------------------------------------------------------_#

>>> exec(open('/home/alumnos/Documents/programacion_ii_bermeo_alison/odoo/custom_addons/equipo_prestamos/scripts/1_contar_equipos.py').read())
Equipos: 4
Préstamos: 1
Préstamos activos: 1


>>> exec(open('/home/alumnos/Documents/programacion_ii_bermeo_alison/odoo/custom_addons/equipo_prestamos/scripts/2_lista_equipos.py').read())
4 equipos registrados: 

Disponible: (0)
Prestado: (4)
EQ-003       LAPTOP ALI
____===___
EQ-001       IMPRESORA INYECCIÒN DE TINTA
____===___
EQ-002       MONITOR LG 32 PULGADAS
____===___
SA-001       SILLA GAMER
____===___
En mantenimiento: (0)



