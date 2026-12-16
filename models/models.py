# -*- coding: utf-8 -*-
from datetime import date
from dateutil.relativedelta import relativedelta
from odoo import api, fields, models, _


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Permite definir las características de una autoescuela'

    name = fields.Char(string='Nombre de la autoescuela', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    examen_ids = fields.Many2many('autoescuela.examen', string='Exámenes')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesores asignados')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos matriculados')
    contacto = fields.Char(string='Contacto')


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Permite definir las características de un profesor de autoescuela'
        # no puede haber dos profesores con el mismo DNI
    _sql_constraints = [
        ('dni_unique', 'UNIQUE(dni)',
         'Ya existe un profesor con ese DNI.'),
    ]
    
    name = fields.Char(string='Nombre del profesor', required=True)
    dni = fields.Char(string='DNI del profesor', required=True)
    coche = fields.Char(string='Coche del profesor')
    matricula = fields.Char(string='Matrícula del coche')
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela asignada')
    incorporacion = fields.Date(string='Fecha de incorporación')
    # campo calculado a partir de la fecha de incorporación
    antiguedad = fields.Integer(string='Antigüedad', compute='_compute_antiguedad')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos del profesor')

    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        hoy = date.today()
        for profesor in self:
            if profesor.incorporacion:
                # años completos desde la incorporación
                profesor.antiguedad = relativedelta(hoy, profesor.incorporacion).years
            else:
                profesor.antiguedad = 0


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Permite definir las características de un alumno'
        # no puede haber dos alumnos con la misma matrícula
    _sql_constraints = [
        ('matricula_unique', 'UNIQUE(matricula)',
         'Ya existe un alumno con ese número de matrícula.'),
    ]

    name = fields.Char(string='Nombre del alumno', required=True)
    dni = fields.Char(string='DNI del alumno', required=True)
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string='Profesor habitual')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')
    domicilio = fields.Char(string='Contacto')
    matricula = fields.Char(string='Número de matrícula')


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Permite definir las características de un examen de conducir realizado o pendiente de realizar'

    # código del examen (la secuencia se añade en la fase de vistas)
    name = fields.Char("Código del Examen", default=lambda self: _('Autogenerado'),
                       copy=False, readonly=True, tracking=True)
    fecha = fields.Date(string='Fecha del Examen')
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas Asociadas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno a Examinar o Ya Examinado', required=True)
    # moneda en euros por defecto
    moneda_id = fields.Many2one('res.currency', string="Moneda",
                                default=lambda self: self.env.ref('base.EUR'))
    precio = fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases = fields.Integer(string='Número de clases')
    carnet = fields.Char(string='Tipo de Carnet', required=True,
                         help="AM = Ciclomotores (hasta 50 cc), "
                              "A1 = Motocicletas (potencia máxima 11 kW), "
                              "A2 = Motocicletas (potencia máxima 35 kW), "
                              "A = Motocicletas y triciclos de motor, "
                              "B = Automóviles (MMA hasta 3.500 kg)")
    aprobado = fields.Boolean(string='Aprobado')

        # texto que se muestra en el título y en el calendario
    @api.depends('name', 'carnet')
    def _compute_display_name(self):
        for examen in self:
            examen.display_name = f"Código Examen: {examen.name} - Carnet: {examen.carnet}"

    # genera el código del examen con la secuencia
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Autogenerado')) == _('Autogenerado'):
                vals['name'] = self.env['ir.sequence'].next_by_code('autoescuela.examen')
        return super().create(vals_list)