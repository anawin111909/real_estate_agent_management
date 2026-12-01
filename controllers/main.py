from datetime import datetime, timedelta

from odoo import http
from odoo.http import request


class RealEstateController(http.Controller):

    # --------------------------------
    # Property Listing
    # --------------------------------
    @http.route(
        "/properties",
        type="http",
        auth="public",
        website=True,
    )
    def property_list(self, **kwargs):

        properties = request.env[
            "real.estate.property"
        ].sudo().search([
            ("status", "=", "available")
        ])

        return request.render(
            "real_estate_agent_management.property_listing",
            {
                "properties": properties,
                "property_count": len(properties),
            }
        )

    # --------------------------------
    # Property Detail
    # --------------------------------
    @http.route(
        "/properties/<int:property_id>",
        type="http",
        auth="public",
        website=True,
    )
    def property_detail(self, property_id, **kwargs):

        property = request.env[
            "real.estate.property"
        ].sudo().browse(property_id)

        if not property.exists() or property.status != "available":
            return request.not_found()

        return request.render(
            "real_estate_agent_management.property_detail",
            {
                "property": property,
            }
        )

    # --------------------------------
    # Book a Viewing
    # --------------------------------
    @http.route(
        "/appointment",
        type="http",
        auth="public",
        website=True,
    )
    def property_appointment(self, property_id=None, **kwargs):

        if not property_id:
            return request.not_found()

        property = request.env[
            "real.estate.property"
        ].sudo().browse(int(property_id))

        if not property.exists():
            return request.not_found()

        if property.status != "available":
            return request.not_found()

        return request.render(
            "real_estate_agent_management.property_appointment",
            {
                "property": property,
            }
        )
    
    # --------------------------------
    # Continue Appointment Booking
    # --------------------------------
    @http.route(
        "/appointment/continue",
        type="http",
        auth="public",
        website=True,
        methods=["POST"],
    )
    def appointment_continue(self, **post):

        # --------------------------------
        # Get Booking Data
        # --------------------------------

        property_id = post.get("property_id")
        name = post.get("name")
        email = post.get("email")
        phone = post.get("phone")
        visit_date = post.get("visit_date")
        visit_time = post.get("visit_time")
        notes = post.get("notes")


        # --------------------------------
        # Validate Property
        # --------------------------------

        if not property_id:
            return request.not_found()

        property = request.env[
            "real.estate.property"
        ].sudo().browse(int(property_id))

        if not property.exists():
            return request.not_found()

        if property.status != "available":
            return request.not_found()


        # --------------------------------
        # Validate Customer Information
        # --------------------------------

        if not name or not email:
            return request.not_found()


        # --------------------------------
        # Validate Date & Time
        # --------------------------------

        if not visit_date or not visit_time:
            return request.not_found()


        # --------------------------------
        # Combine Date + Time
        # --------------------------------

        try:
            visit_datetime = datetime.strptime(
                f"{visit_date} {visit_time}", "%Y-%m-%d %H:%M"
            )
        except ValueError:
            return request.not_found()


        # --------------------------------
        # Find Existing Customer
        # --------------------------------

        partner = request.env[
            "res.partner"
        ].sudo().search(
            [
                ("email", "=", email),
            ],
            limit=1,
        )


        # --------------------------------
        # Create Customer if Not Found
        # --------------------------------

        if not partner:

            partner = request.env[
                "res.partner"
            ].sudo().create(
                {
                    "name": name,
                    "email": email,
                    "phone": phone,
                }
            )


        # --------------------------------
        # Create Property Visit
        # --------------------------------

        visit = request.env[
            "real.estate.visit"
        ].sudo().create(
            {
                "property_id": property.id,
                "customer_id": partner.id,
                "visit_date": visit_datetime,
                "status": "scheduled",
                "notes": notes,
            }
        )


        # --------------------------------
        # calendar event
        # --------------------------------

        # Agent who will see the event in their calendar.
        # Uses the property's agent; falls back to the Administrator.
        agent = (
            property.agent_id
            or request.env.ref("base.user_admin")
        ).sudo()

        calendar_event = request.env[
            "calendar.event"
        ].sudo().create(
            {
                "name": "Property Viewing - %s" % property.name,
                "start": visit_datetime,
                "stop": visit_datetime + timedelta(hours=1),
                "allday": False,
                "user_id": agent.id,
                "partner_ids": [(6, 0, [partner.id, agent.partner_id.id])],
                "location": property.address,
            }
        )

        visit.write({
            "calendar_event_id": calendar_event.id,
            "agent_id": agent.id,
        })


        # --------------------------------
        # Booking Confirmation
        # --------------------------------

        return request.render(
            "real_estate_agent_management.property_appointment_confirmation",
            {
                "property": property,
                "partner": partner,
                "visit": visit,
            }
        )