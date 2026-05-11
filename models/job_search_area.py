# -*- coding: utf-8 -*-
from odoo import models, fields


class JobSearchArea(models.Model):
    _name = "job.search.area"
    _description = "Job Search Aria"
    _order = "sequence, name"

    name = fields.Char(
        string="Name",
        required=True
    )

    description = fields.Text(
        string="Description"
    )

    active = fields.Boolean(
        string="Active",
        default=True
    )

    sequence = fields.Integer(
        string="Sequence",
        default=10
    )

    color = fields.Integer(
        string="Color"
    )
