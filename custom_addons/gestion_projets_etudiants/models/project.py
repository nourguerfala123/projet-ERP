
from odoo import models, fields


class StudentProject(models.Model):
    _name = 'student.project'
    _description = 'Projet Étudiant'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'deadline asc'

    name = fields.Char(
        string='Nom du projet',
        required=True,
        tracking=True
    )

    description = fields.Text(
        string='Description'
    )

    trainer_id = fields.Many2one(
        'res.users',
        string='Formateur',
        default=lambda self: self.env.user,
        required=True
    )

    student_ids = fields.Many2many(
        'res.users',
        string='Étudiants assignés'
    )

    deadline = fields.Date(
        string='Date limite',
        tracking=True
    )

    state = fields.Selection(
        [
            ('draft', 'Brouillon'),
            ('in_progress', 'En cours'),
            ('done', 'Terminé'),
            ('cancelled', 'Annulé'),
        ],
        string='État',
        default='draft',
        tracking=True
    )
