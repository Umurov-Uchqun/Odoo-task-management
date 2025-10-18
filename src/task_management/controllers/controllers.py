# -*- coding: utf-8 -*-
# from odoo import http


# class TaskManagement(http.Controller):
#     @http.route('/task_management/task_management', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/task_management/task_management/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('task_management.listing', {
#             'root': '/task_management/task_management',
#             'objects': http.request.env['task_management.task_management'].search([]),
#         })

#     @http.route('/task_management/task_management/objects/<model("task_management.task_management"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('task_management.object', {
#             'object': obj
#         })

