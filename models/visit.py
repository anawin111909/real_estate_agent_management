from odoo import models, fields, api
from odoo.exceptions import ValidationError


class PropertyVisit(models.Model):
    _name = "real.estate.visit"
    _description = "Property Visit"

    property_id = fields.Many2one(
        comodel_name="real.estate.property",
        string="Property",
        required=True,
    )

    customer_id = fields.Many2one(
        comodel_name="res.partner",
        string="Customer",
        required=True,
    )

    agent_id = fields.Many2one(
        comodel_name="res.users",
        string="Agent",
    )

    visit_date = fields.Datetime(
        string="Visit Date",
        required=True,
    )

    status = fields.Selection(
        selection=[
            ("scheduled", "Scheduled"),
            ("completed", "Completed"),
            ("cancelled", "Cancelled"),
            ("no_show", "No-show"),
        ],
        string="Status",
        required=True,
        default="scheduled",
    )

    visit_ids = fields.One2many(
        comodel_name="real.estate.visit",
        inverse_name="property_id",
        string="Visits",
    )

    notes = fields.Text(
        string="Notes"
    )

    calendar_event_id = fields.Many2one(
    comodel_name="calendar.event",
    string="Calendar Event",
    readonly=True,
    copy=False,
)

    @api.constrains("visit_date", "status")
    def _check_visit_date(self):
        for visit in self:
            if not visit.visit_date:
                continue
            now = fields.Datetime.now()

            if visit.status == "scheduled" and visit.visit_date < now:
                raise ValidationError(
                    "Scheduled visits cannot be in the past."
                )
            
            if visit.status == "completed" and visit.visit_date > now:
                raise ValidationError(
                    "Completed visits cannot be in the future."
                )