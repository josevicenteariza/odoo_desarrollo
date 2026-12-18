from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging

class Dish(models.Model):
    _name = 'kitchen_josevicente.dish'
    _description = 'Plato de la carta'
    
    _logger = logging.getLogger(__name__)

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")
    
    price = fields.Float(
        float="Precio",
        required=True,
        help="Precio del plato"
    )
    
    preparation_time = fields.Integer(
        Integer="Tiempo de preparación",
        help="Tiempo que tarda en prepararse el plato"
    )
    
    available = fields.Boolean(
        Boolean="Disponible",
        default=True,
        help="Estado del plato"
    )
    
    discount = fields.Float(
        string="Descuento(%)",
        default=True,
        help="Estado del plato"
    )
    
    price_with_vat = fields.Float(
    string="Código",
    compute="_compute_price_with_vat",
    help="Código generado automáticamente a partir de la categoría"
    )
    
    final_price = fields.Float(
        string = "Precio final",
        required = True,
        compute="_compute_final_price",
        store=True,
        help = "Precio final del plato"
    )
    
    category_id = fields.Many2one(
        'kitchen_josevicente.category',
        string="Plato",
        ondelete='set null',
        help="Categoría a la que pertenece este plato")

    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir de la categoría")

    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:
            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "PLT_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)
                
    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            dish.price_with_vat = dish.price * 1.10
                           
    @api.depends('price', 'discount')
    def _compute_final_price(self):
        for dish in self:
            dish.price * (1 - dish.discount / 100.0)
            if dish.discount == 0:
                dish.final_price = dish.price
                
    @api.constrains('price')
    def _check_price(self):
        for dish in self:
            if dish.price < 0:
                raise ValidationError(
                    "El precio debe ser mayor a 0.")
                
    @api.constrains('preparation_time')
    def _check_preparation_time(self):
        for dish in self:
            if dish.preparation_time and not 1 <= dish.preparation_time <= 240:
                raise ValidationError(
                    "El tiempo de preparación debe estar entre 1 y 240 minutos.")
                
    @api.constrains('discount')
    def _check_price(self):
        for dish in self:
           if dish.discount and not 0 <= dish.discount <= 100:
                raise ValidationError(
                    "El descuento debe estar entre 0 y 100 %.")

