from odoo import models,fields

class Report(models.Model):

    _name="report"
    _description="Report"

    name=fields.Many2one("res.partner")