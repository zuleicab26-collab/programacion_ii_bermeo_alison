#Inicia de modelo 
Equipo=env['equipo.prestamos.equipo']

#recuperar datos de la base de datos
equipos = Equipo.search([])

#imprimir ids
equipos
etiquetas.ids

#ver lista de un campo especifico 
etiquetas.mapped('name')

#tamaño de un arreglo de modelos 
len(arreglo)
len(etiquetas)

#filtrar datos de base de datos 
equipos.filtered(lambda e: e.estado == 'disponible')

#ordenar por un campo?
equipos.sorted(key=lambda e: (e.categoria, e.name))

#borrar cache de shell
env.cr.rollback()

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
for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)



Equipo=env['equipo.prestamos.prestamo']
equipos=Equipo.search([])
for prestamo in equipos:
    print("Nombre del equipo:"+equipo.name)
    if(equipo.marca_id):
        print("marca:"+equipo.marca_id.name)

#--------------------------------------------------------------------#

#Contexto usuario 
env.user.name

#Consulta de grupos de usuario 
env.ref('base.group_user')

#Consulta de contexto
env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}

#sudo - privilegios 
env['equipos.prestamos.prestamo'].sudo().search_count([])

#Consultas 
Equipo.search([('estado','=','disponible')])

Equipo.search([('estado', '=', 'disponible'),('name', '=','nueva laptop')])


#
Equipo.search([], order='name desc', limit=2, offset=0)


#
for equipo in equipos:
     print("Equipo nombre", equipo.name)
     print("Equipo codigo", equipo.codigo)
 
Equipo nombre LAPTOP ALI
Equipo codigo EQ-003
Equipo nombre IMPRESORA INYECCIÒN DE TINTA
Equipo codigo EQ-001
Equipo nombre MONITOR LG 32 PULGADAS
Equipo codigo EQ-002



for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print("nombre equipo:",equipo.name)
 
nombre equipo: SILLA GAMER
nombre equipo: MONITOR LG 32 PULGADAS
nombre equipo: LAPTOP ALI
nombre equipo: IMPRESORA INYECCIÒN DE TINTA



contar_equipos = Equipo.search_count([])
print("cantidad equipos", contar_equipos)
cantidad equipos 4



cantidad_equipos_disponibles = Equipo.search_count([('estado','=','disponible')])
print("cantidad de equipos disponibles:", cantidad_equipos_disponibles)
cantidad de equipos disponibles: 0


>>> cantidad_equipos_mantenimiento  = Equipo.search_count([('estado','=','mantenimiento')])
>>> print("cantidad de equipos mantenimiento:", cantidad_equipos_mantenimiento)
cantidad de equipos mantenimiento: 0



>>> Equipo.search_count([('estado','=', 'disponible')])
>>> Equipo.search_count([('estado','!=', 'disponible')])
>>> Equipo.search_count([('estado','in', ['disponible', 'mantenimiento'])])


equipos=Equipo.search_count([('name','like','ALISON')]) #o es mayuscula o es minuscula(busca con el match que tenga la palabra sea mayusacula, minuscula o ambas
equipos
0



>>> equipos=Equipo.search([('estado','not in', ['disponible', 'mantenimiento'])])
>>> equipos
equipo.prestamos.equipo(1, 2, 3, 4)


>>> equipos=Equipo.search_count([('name','not like','ALISON')])
>>> equipos
4


>>> equipos=Equipo.search_count([('estado','=', 'disponible')])
>>> equipos
0


>>> equipos=Equipo.search_count([('estado','!=', 'disponible')])
>>> equipos
4


>>> equipos=Equipo.search_count([('estado','in', ['disponible', 'mantenimiento'])])
>>> equipos
0


>>> equipos=Equipo.search_count([('id','>=', 3)])
>>> equipos
2


>>> equipos=Equipo.search_count([('id','>', 3)])
>>> equipos
1


>>> equipos=Equipo.search_count([('id','<=', 3)])
>>> equipos
3


>>> equipos=Equipo.search_count([('id','<', 3)])
>>> equipos
2


>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','impresora')])
>>> equipo
equipo.prestamos.equipo(2,)


>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','laptoop')])
>>> equipos
equipo.prestamos.equipo()


def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)


>>> equipos=dominio_equipos('Laptop')
>>> equipos
equipo.prestamos.equipo()


>>> equipos=dominio_equipos('Laptop', True)
>>> for equipo in equipos:
...     print("nombre equipo:", equipo.name)
... nombre equipo: LAPTOP ALI







