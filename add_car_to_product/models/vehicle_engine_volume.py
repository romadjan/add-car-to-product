from odoo import models, fields


class VehicleEngineVolume(models.Model):
    _name = 'vehicle.engine.volume'
    _description = 'Engine Volume'

    volume = fields.Char(string='Engine Volume', required=True)
    name = fields.Char(required=True)
