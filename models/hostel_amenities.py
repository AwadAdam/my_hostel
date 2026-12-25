from odoo import api, fields, models

class HostelAmenities(models.Model):
    _name = "hostel.amenities"
    _description = "Hostel Amenities"

    name = fields.Char(string="Amenity Name", required=True)
    active = fields.Boolean(
        "Active", default=True, help="Activate/Deactivate whether this amenity is available or not"
    )