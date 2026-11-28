from odoo import models, fields, api


class Property(models.Model):
    _name = "real.estate.property"
    _description = "Property"

    name = fields.Char (
        string="Name",
        required=True
    )

    property_code = fields.Char(
        string="Property Code",
        required=True,
    )

    address = fields.Text(
        string="Address",
        required=True
    )

    price = fields.Float(
        string="Price",
        required=True
    )

    owner_id = fields.Many2one(
        comodel_name="res.partner",
        required=True,
    )

    description = fields.Text(
        string="Description"
    )

    image = fields.Image(
        string="Image"
    )

    status = fields.Selection(
        selection=[
            ('available', 'Available'),
            ('sold', 'Sold'),
            ('unavailable', 'Unavailable')
        ],
        string="Status",
        required=True,
    )

    visit_ids = fields.One2many(
        comodel_name="real.estate.visit",
        inverse_name="property_id",
        string="Visits",
    )

    visit_count = fields.Integer(
        string="Visit Count",
        compute="_compute_visit_count",
    )

    @api.depends("visit_ids.status")
    def _compute_visit_count(self):
        for property in self:
            property.visit_count = len(
                property.visit_ids.filtered(
                    lambda visit: visit.status == "completed"
                )
            )
    