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

JOB_SOURCE_INDEED = "indeed"
JOB_SOURCE_STEP_STONE = "step_stone"
JOB_SOURCE_LINKED_IN = "linked_in"
JOB_SOURCE_XING = "xing"
JOB_SOURCE_JOB_MESSE = "job_messe"
JOB_SOURCE_JOB_CENTER = "job_center"
JOB_SOURCE_JOB_AGENTUR = "job_agentur"
JOB_SOURCE_OTHER = "other"

JOB_SOURCES = [
    (JOB_SOURCE_INDEED, "Indeed"),
    (JOB_SOURCE_STEP_STONE, "StepStone"),
    (JOB_SOURCE_LINKED_IN, "LinkedIn"),
    (JOB_SOURCE_XING, "XING"),
    (JOB_SOURCE_JOB_MESSE, "Job Messe"),
    (JOB_SOURCE_JOB_CENTER, "Jobzenter"),
    (JOB_SOURCE_JOB_AGENTUR, "Arbeitsagentur"),
    (JOB_SOURCE_OTHER, _("Other")),
]

APPLICATION_PROCESS_INDEED = "indeed"
APPLICATION_PROCESS_STEP_STONE = "step_stone"
APPLICATION_PROCESS_LINKED_IN = "linked_in"
APPLICATION_PROCESS_XING = "xing"
APPLICATION_PROCESS_WEB = "web"
APPLICATION_PROCESS_JOB_AGENTUR = "job_agentur"
APPLICATION_PROCESS_OTHER = "other"

APPLICATION_PROCESSES = [
    (APPLICATION_PROCESS_INDEED, "Indeed"),
    (APPLICATION_PROCESS_STEP_STONE, "StepStone"),
    (APPLICATION_PROCESS_LINKED_IN, "LinkedIn"),
    (APPLICATION_PROCESS_XING, "XING"),
    (APPLICATION_PROCESS_WEB, "Web"),
    (APPLICATION_PROCESS_JOB_AGENTUR, "Arbeitsagentur"),
    (APPLICATION_PROCESS_OTHER, _("Other"))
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

    job_source = fields.Selection(
        selection=JOB_SOURCES,
        string=_("Job source"),
        default=JOB_SOURCE_OTHER,
        required=True
    )

    application_process = fields.Selection(
        selection=APPLICATION_PROCESSES,
        string=_("Application Process"),
        default=APPLICATION_PROCESS_OTHER,
        required=True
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

    message_ids = fields.One2many(
        comodel_name="job.application.message",
        inverse_name="application_id",
        string="Messages"
    )
