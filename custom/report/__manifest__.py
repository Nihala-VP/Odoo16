{
    'name': 'Report',
    'version': '1.0',
    'summary': 'Report Management',
    'category': 'Reports',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'reports/ir_action_report.xml',
        'reports/ir_action_report_temp.xml',
        'wizard/report_wizard.xml',
        'views/report.xml',
        
        
        ],
    'installable': True,
    'application': True,
}
