# -*- coding: utf-8 -*-
# from odoo import http


# class SaccoEmailOtp(http.Controller):
#     @http.route('/sacco_email_otp/sacco_email_otp', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sacco_email_otp/sacco_email_otp/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sacco_email_otp.listing', {
#             'root': '/sacco_email_otp/sacco_email_otp',
#             'objects': http.request.env['sacco_email_otp.sacco_email_otp'].search([]),
#         })

#     @http.route('/sacco_email_otp/sacco_email_otp/objects/<model("sacco_email_otp.sacco_email_otp"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sacco_email_otp.object', {
#             'object': obj
#         })
