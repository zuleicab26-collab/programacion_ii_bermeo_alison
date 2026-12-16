from odoo import api, fields, models


class Venta(models.Model):
    _name = 'venta.motos.venta'
    _description = 'Venta de motocicleta'
    _order = 'fecha_venta desc, id desc'

    name = fields.Char(string='N.º de venta', required=True, index=True)
    moto_id = fields.Many2one(
        comodel_name='venta.motos.moto',
        string='Motocicleta',
        required=True,
        ondelete='restrict',
        index=True,
    )
    cliente = fields.Char(string='Cliente', required=True)
    cedula = fields.Char(string='Cédula / RUC')
    vendedor = fields.Char(string='Vendedor')
    fecha_venta = fields.Date(
        string='Fecha de venta',
        default=fields.Date.context_today,
        required=True,
    )
    cantidad = fields.Integer(string='Cantidad', default=1)
    precio_unitario = fields.Float(string='Precio unitario (USD)')
    descuento = fields.Float(string='Descuento (%)', default=0.0)
    total = fields.Float(
        string='Total (USD)',
        compute='_compute_total',
        store=True,
    )
    forma_pago = fields.Selection([
        ('contado', 'Contado'),
        ('credito', 'Crédito'),
        ('transferencia', 'Transferencia'),
    ], string='Forma de pago', default='contado')
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('confirmada', 'Confirmada'),
        ('entregada', 'Entregada'),
        ('cancelada', 'Cancelada'),
    ], string='Estado', default='borrador', required=True)

    moto_marca = fields.Char(related='moto_id.marca', string='Marca', store=True)
    moto_tipo = fields.Selection(related='moto_id.tipo', string='Tipo de moto', store=True)

    @api.depends('cantidad', 'precio_unitario', 'descuento')
    def _compute_total(self):
        for venta in self:
            bruto = venta.cantidad * venta.precio_unitario
            venta.total = bruto * (1 - venta.descuento / 100.0)