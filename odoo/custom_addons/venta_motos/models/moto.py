from odoo import fields, models


class Moto(models.Model):
    _name = 'venta.motos.moto'
    _description = 'Motocicleta en venta'
    _order = 'marca, modelo'

    name = fields.Char(string='Nombre comercial', required=True)
    codigo = fields.Char(string='Código', required=True, index=True)
    marca = fields.Char(string='Marca', required=True)
    modelo = fields.Char(string='Modelo', required=True)
    tipo = fields.Selection([
        ('scooter', 'Scooter'),
        ('naked', 'Naked'),
        ('deportiva', 'Deportiva'),
        ('enduro', 'Enduro / Doble propósito'),
        ('cruiser', 'Cruiser / Clásica'),
        ('trabajo', 'Trabajo'),
    ], string='Tipo')
    cilindrada = fields.Integer(string='Cilindrada (cc)')
    anio = fields.Integer(string='Año modelo')
    precio = fields.Float(string='Precio de venta (USD)')
    stock = fields.Integer(string='Stock', default=0)
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('agotada', 'Agotada'),
        ('descontinuada', 'Descontinuada'),
    ], string='Estado', default='disponible', required=True)

    venta_ids = fields.One2many(
        comodel_name='venta.motos.venta',
        inverse_name='moto_id',
        string='Ventas',
    )