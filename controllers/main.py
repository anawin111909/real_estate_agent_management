from odoo import http
from odoo.http import request

class RealEstateController(http.Controller):

    @http.route(
        "/properties",
        type="http",
        auth="public",
        website=True,
    )
    def property_list(self, **kwargs):
        
        properies = request.env["real.estate.property"].sudo().search([
            ("status", "=", "available")
        ])

        return request.render(
            "real_estate_agent_management.property_listing",
            {
                "properties": properies,
                "property_count": len(properies),
            }
        )

    @http.route(
        "/properties/<int:property_id>",
        type="http",
        auth="public",
        website=True
    )
    def property_detail(self, property_id, **kwargs):

            property = request.env["real.estate.property"].sudo().browse(property_id)

            if not property.exists():
                return request.not_found()

            if property.status != "available":
                return request.not_found()

            return request.render(
                "real_estate_agent_management.property_detail",
                {
                    "property": property,
                }
            )