# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class sacco_email_otp(models.Model):
#     _name = 'sacco_email_otp.sacco_email_otp'
#     _description = 'sacco_email_otp.sacco_email_otp'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
