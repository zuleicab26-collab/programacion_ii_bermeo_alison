from odoo import fields, models


class Cliente(models.Model):
    _name = 'equipo.prestamos.cliente'
    _description = 'Cliente de venta de motocicletas'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    cedula = fields.Char(string='Cédula', required=True)
    correo = fields.Char(string='Correo')
    telefono = fields.Char(string='Teléfono')
    compras = fields.Integer(string='Compras', default=0)
