{
    'name': 'Employee Duty Resumption API',
    'version': '16.0.1.0.0',
    'summary': 'Provides an API for employee duty resumption data',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/duty_resumption_views.xml',
    ],
    'installable': True,
    'application': False,
}
