from odoo import fields, models, api, _


class HostelRoomCopy(models.Model):
    _name = "hostel.room.copy"
    _inherit = "hostel.room"
    _description = "Hostel Room Iformation Copy"

    amenities_ids = fields.Many2many(
        "hostel.amenities",
        "hostel_room_copy_amenities_rel",
        "room_copy_id",
        "amenity_id",
        string="Amenities",
        domain=[("active", "=", True)],
        help="Select amenities available in this room",
    )
