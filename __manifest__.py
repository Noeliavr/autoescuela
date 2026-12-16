# -*- coding: utf-8 -*-
{
    'name': "autoescuela",
    'summary': "Gestión de autoescuelas, profesores, alumnos y exámenes",
    'description': """
Aplicación para gestionar autoescuelas: profesores, alumnos y exámenes.
    """,
    'author': "Alfonso y Noelia",
    'website': "https://github.com/noeliavr/autoescuela",
    'category': 'Education',
    'version': '0.1',
    'license': 'LGPL-3',
    # módulos de los que depende
    'depends': ['base'],
    # archivos que se cargan (se irán añadiendo)
    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/autoescuela_alumno_view.xml',
        'views/autoescuela_autoescuela_view.xml',
        'views/autoescuela_examen_view.xml',
        'views/autoescuela_profesor_view.xml',
        'views/autoescuela_menus.xml',
        'reports/autoescuela_alumno_report.xml',
        'reports/autoescuela_autoescuela_report.xml',
        'reports/autoescuela_examen_report.xml',
        'reports/autoescuela_profesor_report.xml',
    ],
    'application': True,
    'installable': True,
    
}