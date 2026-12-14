{
    'name': 'Flous Flow Shop Floor',
    'version': '20.0.0.0.0',
    'category': 'Manufacturing/Manufacturing',
    'summary': 'Dedicated standard-style Shop Floor work order screen.',
    'description': """
Dedicated Shop Floor entry point for Odoo 20 manufacturing work orders.

The module intentionally uses Odoo's native mrp.workorder model, actions,
timers and work order buttons. Employee productivity and payroll integration
remain in the separate ff_mrp_employee_productivity module.
""",
    'author': 'Flous Flow',
    'website': 'https://flousflow.com',
    'license': 'LGPL-3',
    'images': [
        'static/description/images/shop_floor_screenshot.png',
    ],
    'depends': ['mrp'],
    'data': [
        'views/shop_floor_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
