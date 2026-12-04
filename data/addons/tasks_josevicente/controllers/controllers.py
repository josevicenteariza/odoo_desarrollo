# from odoo import http


# class TasksJosevicente(http.Controller):
#     @http.route('/tasks_josevicente/tasks_josevicente', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_josevicente/tasks_josevicente/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_josevicente.listing', {
#             'root': '/tasks_josevicente/tasks_josevicente',
#             'objects': http.request.env['tasks_josevicente.tasks_josevicente'].search([]),
#         })

#     @http.route('/tasks_josevicente/tasks_josevicente/objects/<model("tasks_josevicente.tasks_josevicente"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_josevicente.object', {
#             'object': obj
#         })

