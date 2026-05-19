from odoo import models, fields, _

STATUS_OPEN = "open"
STATUS_APPLIED = "applied"
STATUS_INTERVIEW = "interview"
STATUS_OFFER = "offer"
STATUS_REJECTED = "rejected"
STATUS_NOT_SUITABLE = "not_suitable"

STATUS_CATEGORY = [
    (STATUS_OPEN, _("Open")),
    (STATUS_APPLIED, _("Applied")),
    (STATUS_INTERVIEW, _("Interview")),
    (STATUS_OFFER, _("Offer")),
    (STATUS_REJECTED, _("Rejected")),
    (STATUS_NOT_SUITABLE, _("Not Suitable")),
]


class JobApplication(models.Model):
    _name = "job.application"
    _description = "Job Application"
    _rec_name = "position"
    _order = "application_date desc, create_date desc"

    application_date = fields.Date(
        string="Application Date",
        default=fields.Date.context_today
    )

    partner_id = fields.Many2one(
        comodel_name="res.partner",
        string="Company / Contact",
        required=True
    )

    company_name = fields.Char(
        string=_("Company name"),
        related='partner_id.commercial_company_name',
        readonly=True
    )

    contact_person = fields.Char(
        string=_("Contact Person"),
        related='partner_id.name',
        readonly=True
    )

    position = fields.Char(
        string=_("Position"),
        required=True
    )

    source = fields.Char(
        string=_("Source")
    )

    application_way = fields.Char(
        string=_("Application Way")
    )

    status = fields.Selection(
        selection=STATUS_CATEGORY,
        string=_("Status"),
        default=STATUS_OPEN,
        required=True
    )

    expiration_date = fields.Date(
        string=_("Expiration Date")
    )

    notes = fields.Text(
        string=_("Notes")
    )

    search_area_id = fields.Many2one(
        comodel_name="job.search.area",
        string=_("Search Area"),
        required=True,
        ondelete="cascade"
    )
