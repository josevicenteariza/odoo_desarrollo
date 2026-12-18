from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import ValidationError

class Sprint(models.Model):
    _name = 'tasks_josevicente.sprint'
    _description = 'Sprints del proyecto'
    
    _name_unique = models.Constraint(
        'UNIQUE(name)',
        "Ya existe un sprint con ese nombre.")

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")
    
    start_date = fields.Date(
        string = "Fecha de inicio",
        required = True,
        default=fields.Datetime.now,
        help = "Introduce aquí la fecha de inicio del sprint"
    )

    duration = fields.Integer(
        string="Duración (días)",
        default=14,
        help="Número de días que dura el sprint")

    end_date = fields.Date(
        string = "Fecha de fin",
        required = True,
        compute="_compute_end_date",
        store=True,
        help = "Introduce aquí la fecha de finalización del sprint"
    )
    
    task_ids = fields.One2many(
        'tasks_josevicente.task',
        'sprint_id',
        string="Tareas del sprint")
    
    priority = fields.Selection(
        selection=[
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('high', 'Alta'),
        ],
        string="Prioridad",
        default='medium',
        help="Prioridad de la tarea"
    )
    
    # CAMPOS COMPUTADOS
    @api.depends('start_date', 'duration')
    def _compute_end_date(self):
        for sprint in self:
            if sprint.start_date and sprint.duration > 0:
                sprint.end_date = sprint.start_date + timedelta(days=sprint.duration)
            else:
                sprint.end_date = sprint.start_date
                
    # VALIDACIONES           
    @api.constrains('duration')
    def _check_duration(self):
        for sprint in self:
            if sprint.duration < 1 or sprint.duration > 30:
                raise ValidationError(
                    "La duración del sprint debe estar entre 1 y 30 días.")