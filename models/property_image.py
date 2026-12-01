from odoo import models, fields


class PropertyImage(models.Model):
    _name = "real.estate.property.image"
    _description = "Property Image"
    _order = "sequence, id"

    property_id = fields.Many2one(
        comodel_name="real.estate.property",
        string="Property",
        required=True,
        ondelete="cascade",
    )

    image = fields.Image(
        string="Image",
        required=True,
    )

    sequence = fields.Integer(
        string="Sequence",
        default=10,
    )

    name = fields.Char(
        string="Description",
    )