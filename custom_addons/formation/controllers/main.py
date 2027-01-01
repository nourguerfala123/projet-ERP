from odoo import http
from odoo.http import request


class FormationController(http.Controller):

    @http.route('/formations', type='http', auth='public', website=True)
    def formations(self, **kwargs):
        domain = [('website_published', '=', True)] + list(request.website.website_domain())
        courses = request.env['slide.channel'].search(domain, order='name')
        return request.render('formation.formation_list', {'courses': courses})
