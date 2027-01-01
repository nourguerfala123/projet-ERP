from odoo import http
from odoo.http import request


class StudentCertificatesController(http.Controller):

    @http.route('/my/certificates', type='http', auth='user', website=True)
    def student_certificates(self, **kwargs):

        return request.render(
            'student_certificates.student_certificates_template',
            {'certificates': []}
        )