from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Menu(models.Model):
    _name = 'kitchen_josevicente.menu'
    _description = 'Menú de cocina'

    name = fields.Char(string="Nombre", required=True)

    total_price = fields.Float(
        string = "Precio final",
        required = True,
        compute="_compute_total_price",
        store=True,
        help = "Precio total del menú"
    )

    is_active = fields.Boolean(
    string="Activo",
    default=True
    )

    date_start = fields.Date(
        string="Fecha de inicio",
        default=fields.Date.context_today
    )

    date_end = fields.Date(
        string="Fecha de fin"
    )

    user_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user
    )
    
    dish_ids = fields.Many2many(
        'kitchen_josevicente.dish',
        string="Platos",
        ondelete='cascade',
        help="Platos que se incluyen en este menú"
    )
    
    @api.depends('dish_ids.final_price')
    def _compute_total_price(self):
        for menu in self:
            # mapped() extrae el valor de un campo de todos los registros
            # y sum() suma la lista resultante
            prices = menu.dish_ids.mapped('final_price')
            menu.total_price = sum(prices)
    
    @api.constrains('is_active', 'dish_ids')
    def _check_dishes_in_active_menu(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError(
                    "El menú activo debe tener platos.")

    @api.constrains('date_start', 'date_end')
    def _check_dates(self):
        for menu in self:
            if menu.date_end and menu.date_end < menu.date_start:
                raise ValidationError(
                    "La fecha de fin no puede ser anterior a la fecha de inicio."
                )