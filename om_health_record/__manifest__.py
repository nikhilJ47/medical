{
    'name': 'Health Record',
    'version': '20.0.0.1.0',
    'category': 'Health',
    'summary': 'Notes and allergies of a patient, signed, and corrected without losing the old version',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'website': 'https://github.com/odoomates/medical',
    'license': 'LGPL-3',
    'depends': ['om_health'],
    'data': [
        'security/ir.access.csv',
        'views/om_health_note_views.xml',
        'views/om_health_note_template_views.xml',
        'views/om_health_allergy_views.xml',
        'views/om_health_encounter_views.xml',
        'views/om_health_patient_views.xml',
        'views/om_health_menus.xml',
    ],
    'demo': [
        'demo/om_health_record_demo.xml',
    ],
    'installable': True,
}
