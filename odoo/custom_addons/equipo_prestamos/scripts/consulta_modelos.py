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
#para hacer grupos con la base de datos
a =Equipo.browse([1,2,3])
b =Equipo.browse([2,3])



#union
a | b
#interseccion 
a & b
#diferencia
a - b


#recorrer un recordset
for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.prestamo']
equipos=Equipo.search([])
for prestamo in equipos:
    print("Nombre del equipo:"+equipo.name)
    if(equipo.marca_id):
        print("marca:"+equipo.marca_id.name)
