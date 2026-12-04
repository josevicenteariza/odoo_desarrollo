# from odoo import http


# class KitchenJosevicente(http.Controller):
#     @http.route('/kitchen_josevicente/kitchen_josevicente', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_josevicente/kitchen_josevicente/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_josevicente.listing', {
#             'root': '/kitchen_josevicente/kitchen_josevicente',
#             'objects': http.request.env['kitchen_josevicente.kitchen_josevicente'].search([]),
#         })

#     @http.route('/kitchen_josevicente/kitchen_josevicente/objects/<model("kitchen_josevicente.kitchen_josevicente"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_josevicente.object', {
#             'object': obj
#         })

