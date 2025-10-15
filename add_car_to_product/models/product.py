from odoo import fields, models, api


class ProductTemplate(models.Model):
    _inherit = "product.template"

    is_autoparts = fields.Boolean(
        string="Is autopart",
        help="Mark this product as an autopart.",
    )


class ProductProduct(models.Model):
    _inherit = "product.product"

    is_autoparts = fields.Boolean(
        string="Autopart",
        related="product_tmpl_id.is_autoparts",
        help="Mark this product as an autopart."
    )
    compatible_vehicle_ids = fields.Many2many(
        comodel_name="fleet.vehicle.model",
        relation="product_product_compatible_vehicle_rel",
        column1="product_id",
        column2="vehicle_model_id"
    )
    for_all_models = fields.Boolean()
    oem = fields.Char()
    ovoko_part_id = fields.Char(string="Ovoko part ID")

    @api.depends('name', 'compatible_vehicle_ids', 'compatible_vehicle_ids.brand_id', 'compatible_vehicle_ids.name',
                 'compatible_vehicle_ids.model_type', 'compatible_vehicle_ids.model_year_from',
                 'compatible_vehicle_ids.model_year_to')
    def _compute_display_name(self):
        for product in self:
            vehicle = product.compatible_vehicle_ids
            if not vehicle:
                display_name = product.name
            else:
                vehicle = vehicle[0]
                year_str = f"({vehicle.model_year_from or ''}-{vehicle.model_year_to or ''})" \
                    if vehicle.model_year_from and vehicle.model_year_to \
                    else f"{vehicle.model_year_from or vehicle.model_year_to or ''}"
                display_name = (f"{product.name} {vehicle.brand_id.name} {vehicle.name} {vehicle.model_type or ''} "
                        f"{year_str}")
            product.display_name = display_name