{
    'name': 'Real Estate Management',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Manage properties and property visits',
    'description': """
        Real Estate Management
        =======================
        Manage properties and property visits.
    """,
    'depends': [
        'base',
        'website',
        'calendar',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/property_views.xml',
        'views/visit_views.xml',
        'data/ir_sequence_data.xml',
        'views/website_property_templates.xml',
        'views/website_booking_templates.xml',
    ],
    'installable': True,
    'application': True,
}