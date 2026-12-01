from odoo import models, fields, api


class Property(models.Model):
    _name = "real.estate.property"
    _description = "Property"


    _property_code_unique = models.Constraint(
                "UNIQUE(property_code)",
                "Property code must be unique.",
    )

    name = fields.Char (
        string="Name",
        required=True
    )

    property_code = fields.Char(
        string="Property Code",
        required=True,
        readonly=True,
        copy=False,
        default="New"
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("property_code", "New") == "New":
                vals["property_code"] = self.env["ir.sequence"].next_by_code(
                    "real.estate.property"
                )
        return super().create(vals_list)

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

    agent_id = fields.Many2one(
        comodel_name="res.users",
        string="Agent",
    )

    description = fields.Text(
        string="Description"
    )

    image = fields.Image(
        string="Image"
    )

    image_ids = fields.One2many(
    comodel_name="real.estate.property.image",
    inverse_name="property_id",
    string="Property Images",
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
    