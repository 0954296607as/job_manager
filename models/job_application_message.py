from odoo import fields, models


class JobApplicationMessage(models.Model):
    _name = "job.application.message"
    _description = "Job Application Message"
    _order = "message_date desc"

    application_id = fields.Many2one(
        "job.application",
        string="Applications",
        required=True,
        ondelete="cascade",
    )

    message_type = fields.Selection([
        ("email_in", "Incoming Email"),
        ("email_out", "Outgoing Email"),
        ("note", "Note"),
        ("phone", "Phone Call"),
        ("website", "Website Info"),
    ], default="email_in", required=True)

    subject = fields.Char(string="Subject")

    contact = fields.Many2one(
        comodel_name="res.partner",
        string="Contact"
    )
    message_date = fields.Datetime(string="Date")
    body = fields.Text(string="Message Text")
    email_url = fields.Char(string="Email URL")
