from odoo import api, fields, models

class ResPartner(models.Model):
    _inherit = "res.partner"

    is_hostel_rector = fields.Boolean(
        "Hostel Rector",
        help="Activate is the following person is a hostel rector",
    )
    assign_room_ids = fields.Many2many(
        'hostel.room',
        string="Assign Rooms",
    )
    count_assign_room = fields.Integer(
        "Number of Assign Rooms",
        compute="_compute_count_room",
    )
    
    @api.depends("assign_room_ids")
    def _compute_count_room(self):
        for partner in self:
            partner.count_assign_room = len(partner.assign_room_ids)