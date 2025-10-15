# from datetime import date
# from odoo import http
# from odoo.http import request
# from odoo.addons.website_sale.controllers.main import WebsiteSale
#
#
# class WebsiteSaleVehicleFilter(WebsiteSale):
#     @http.route([
#         '/shop',
#         '/shop/page/<int:page>',
#         '/shop/category/<model("product.public.category"):category>',
#         '/shop/category/<model("product.public.category"):category>/page/<int:page>',
#     ], type='http', auth='public', website=True, sitemap=WebsiteSale.sitemap_shop)
#     def shop(self, page=0, category=None, search='', **post):
#         vehicle_filters = {
#             'brand_id': post.get('vehicle_brand'),
#             'model_id': post.get('vehicle_model'),
#             'year': post.get('vehicle_year'),
#             'volume': post.get('vehicle_volume'),
#         }
#         vehicle_domain = self._build_vehicle_domain(vehicle_filters)
#         if vehicle_domain:
#             post['vehicle_domain'] = vehicle_domain
#         response = super(WebsiteSaleVehicleFilter, self).shop(
#             page=page, category=category, search=search, **post
#         )
#         if hasattr(response, 'qcontext'):
#             response.qcontext.update({
#                 'vehicle_brands': self._get_vehicle_brands(),
#                 'selected_brand': vehicle_filters['brand_id'],
#                 'selected_model': vehicle_filters['model_id'],
#                 'selected_year': vehicle_filters['year'],
#                 'selected_volume': vehicle_filters['volume'],
#                 'available_years': self._get_available_years(),
#                 'available_volumes': self._get_available_volumes(),
#             })
#
#         return response
