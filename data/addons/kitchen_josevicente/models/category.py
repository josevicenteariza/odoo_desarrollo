from odoo import models, fields, api

class Category(models.Model):
    _name = 'kitchen_josevicente.category'
    
    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")