from odoo import models, fields, api
from odoo.exceptions import ValidationError


class FleetVehicleModel(models.Model):
    _inherit = 'fleet.vehicle.model'

    model_year_from = fields.Integer()
    model_year_to = fields.Integer()
    model_type = fields.Char()
    volume_id = fields.Many2one('vehicle.engine.volume', string='Engine Volume')
    ovoko_car_id = fields.Char()

    @api.constrains('model_year_from', 'model_year_to')
    def _check_years(self):
        for rec in self:
            if rec.model_year_from and rec.model_year_to and rec.model_year_from > rec.model_year_to:
                raise ValidationError(
                    f'Years from ({rec.model_year_from}) must be less than or equal to years to ({rec.model_year_to})!')
