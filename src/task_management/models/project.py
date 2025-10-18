from odoo import models, fields, api

class Project(models.Model):
    _name = 'tasks.project'
    _description = 'Project'

    name = fields.Char('Project Name', required=True)
    task_ids = fields.One2many('tasks.task', 'project_id', string='Tasks')
    responsible_id = fields.Many2one('res.users', string='Responsible')

