from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Menu(models.Model):

    total_price = fields.Float(
        string = "Precio final",
        required = True,
        compute="_compute_total_price",
        store=True,
        help = "Precio total del menú"
    )
    
    dish_ids = fields.Many2many(
        'kitchen_josevicente.dish',
        string="Plato",
        ondelete='cascade',
        help="Platos que se incluyen en este menú"
    )
    
    
    @api.depends('dish_ids.final_price')
    def _compute_code(self):
        for dish in self:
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
                
                
    @api.constrains('dish_ids')
    def _check_dish_name_unique(self):
        for menu in self:
            if not menu.dish_ids._name_unique:
                raise ValidationError(
                    "El nombre del plato no puede estar repetido.")