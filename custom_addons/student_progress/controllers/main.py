from odoo import http
from odoo.http import request


class StudentProgressController(http.Controller):

    @http.route('/my/progress', type='http', auth='user', website=True)
    def student_progress(self, **kwargs):

        student = request.env.user.partner_id

        enrollments = request.env['slide.channel.partner'].sudo().search([
            ('partner_id', '=', student.id)
        ])

        courses = []

        for enrollment in enrollments:
            courses.append({
                'name': enrollment.channel_id.name,
                'progress': enrollment.completion,
            })

        return request.render(
            'student_progress.student_progress_template',
            {'courses': courses}
        )
