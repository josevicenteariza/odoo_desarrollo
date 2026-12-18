from odoo import models, fields, api
from datetime import timedelta

class Technology(models.Model):
    _name = 'tasks_josevicente.technology'
    _description = 'Tecnologías del proyecto'
    
    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    image = fields.Image(
        string="Logo",
        max_width=256,
        max_height=256,
        help="Logo de la tecnología"
    )
    
    task_ids = fields.Many2many(
        'tasks_josevicente.task',
        string="Tareas",
        help="Tareas en las que se usa esta tecnología")