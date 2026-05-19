# -*- coding: utf-8 -*-
from odoo import models, fields, api


class JobSearchArea(models.Model):
    _name = "job.search.area"
    _description = "Job Search Aria"
    _order = "sequence, name"

    name = fields.Char(
        string="Name",
        required=True
    )

    description = fields.Text(
        string="Description",
        default=""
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

    application_ids = fields.One2many(
        comodel_name="job.application",
        inverse_name="search_area_id",
        string="Applications"
    )

    application_count = fields.Integer(
        string="Applications Count",
        compute="_compute_application_count"
    )

    @api.depends("application_ids")
    def _compute_application_count(self):
        for area in self:
            area.application_count = len(area.application_ids)

    def action_open_applications(self):
        self.ensure_one()

        return {
            "type": "ir.actions.act_window",
            "name": self.name,
            "res_model": "job.application",
            "view_mode": "list,form",
            "domain": [("search_area_id", "=", self.id)],
            "context": {
                "default_search_area_id": self.id,
            },
        }
