from odoo import fields, models

class Task(models.Model):
    _name = 'tasks.task'
    _description = 'Task'

    project_id = fields.Many2one('tasks.project', string='Project')
    name = fields.Char('Task Name', required=True)
    status = fields.Selection(
        [
            ('todo', 'To Do'),
            ('in_progress', 'In Progress'),
            ('ready_for_testing', 'Ready for Testing'),
            ('done', 'Done'),
        ]
    )
    assignee_id = fields.Many2one('res.users', string='Assignee')