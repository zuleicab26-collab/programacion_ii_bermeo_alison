from odoo import fields, models


class Moto(models.Model):
    _name = 'equipo.prestamos.moto'
    _description = 'Motocicleta'
    _order = 'marca, modelo'

    marca = fields.Char(string='Marca', required=True)
    modelo = fields.Char(string='Modelo', required=True)
    cilindrada = fields.Char(string='Cilindrada')
    precio = fields.Char(string='Precio')
