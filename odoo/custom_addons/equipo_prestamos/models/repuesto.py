from odoo import fields, models


class Repuesto(models.Model):
    _name = 'equipo.prestamos.repuesto'
    _description = 'Repuestos y consumibles'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código', required=True)
    categoria = fields.Char(string='Categoría')
    precio = fields.Float(string='Precio')
    stock = fields.Integer(string='Stock', default=0)
