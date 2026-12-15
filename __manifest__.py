# -*- coding: utf-8 -*-
{
    'name': "autoescuela",
    'summary': "Gestión de autoescuelas, profesores, alumnos y exámenes",
    'description': """
Aplicación para gestionar autoescuelas: profesores, alumnos y exámenes.
    """,
    'author': "Alfonso y Noelia",
    'website': "https://github.com/USUARIO_ALFONSO/autoescuela",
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
    ],
    'application': True,
    'installable': True,
    
}