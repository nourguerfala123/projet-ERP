
from odoo import models, fields


class StudentProjectSubmission(models.Model):
    _name = 'student.project.submission'
    _description = 'Soumission de projet étudiant'
    _order = 'submission_date desc'

    project_id = fields.Many2one(
        'student.project',
        string='Projet',
        required=True,
        ondelete='cascade'
    )

    student_id = fields.Many2one(
        'res.users',
        string='Étudiant',
        default=lambda self: self.env.user,
        required=True
    )

    submission_date = fields.Datetime(
        string='Date de soumission',
        default=fields.Datetime.now
    )

    file_attachment_ids = fields.Many2many(
        'ir.attachment',
        string='Fichiers soumis'
    )

    grade = fields.Float(
        string='Note sur 20'
    )

    feedback = fields.Text(
        string='Commentaire du formateur'
    )

    state = fields.Selection(
        [
            ('submitted', 'Soumis'),
            ('evaluated', 'Évalué'),
        ],
        string='État',
        default='submitted'
    )
