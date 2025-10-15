{
    "name": "Add car to product",
    "version": "17.0.1.1.0",
    "depends": [
        "fleet",
        "stock",
        "website_sale",
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/fleet_security.xml",
        "views/fleet_vehicle_model_views.xml",
        "views/product_template_views.xml",
        "views/product_product_views.xml",
        "views/shop_template.xml",
    ],
    'assets': {
        'web.assets_backend': [
            'add_car_to_product/static/src/js/years_range_fields.js',
            'add_car_to_product/static/src/js/portal_product_filter.js',
            'add_car_to_product/static/src/xml/years_range_field.xml',
        ],
    },
    "license": "AGPL-3",
    "installable": True,
    "application": True,
}
