from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from odoo.exceptions import UserError
from odoo.tools.translate import _


class BaseArchive(models.AbstractModel):
    _name = "base.archive"
    active = fields.Boolean(default=True)

    def do_archive(self):
        for record in self:
            record.active = not record.active


class HostelRoom(models.Model):
    _name = "hostel.room"
    _inherit = ["base.archive"]
    _description = "Hostel Room"

    currency_id = fields.Many2one(
        "res.currency",
        string="Currency",
    )
    rent_amount = fields.Monetary("Rent Amount", help="Enter rent amount per month")
    hostel_id = fields.Many2one(
        "hostel.hostel",
        string="Hostel",
        store=True,
        help="Select hostel for this room",
    )
    state = fields.Selection(
        [("draft", "unavailable"), ("available", "avialable"), ("closed", "closed")],
        string="State",
        default="draft",
    )
    student_ids = fields.One2many(
        "hostel.student",
        "room_id",
        string="Students",
        help="List of students assigned to this room",
    )
    amenities_ids = fields.Many2many(
        "hostel.amenities",
        "hostel_room_amenities_rel",
        "room_id",
        "amenity_id",
        string="Amenities",
        domain=[("active", "=", True)],
        help="Select amenities available in this room",
    )
    room_no = fields.Char(
        string="Room Number",
        required=True,
    )

    student_per_room = fields.Integer(
        string="Students per Room",
        required=True,
        help="Enter the maximum number of students allowed in this room",
    )

    availability = fields.Float(
        compute="_compute_check_availability",
        string="Availability",
        store=True,
        help="Number of available slots in this room",
    )

    _sql_constraints = [
        (
            "room_no_unique",
            "UNIQUE(room_no)",
            "Room Number must be unique.",
        )
    ]

    @api.constrains("rent_amount")
    def _check_rent_amount(self):
        for record in self:
            if record.rent_amount < 0:
                raise ValidationError(_("Rent amount cannot be negative."))

    @api.depends("student_per_room", "student_ids")
    def _compute_check_availability(self):
        for rec in self:
            rec.availability = rec.student_per_room - len(rec.student_ids)

    @api.model
    def is_allowed_transition(self, old_state, new_state):
        allowed = [("draft", "available"), ("available", "closed"), ("closed", "draft")]
        return (old_state, new_state) in allowed

    def change_state(self, new_state):
        for room in self:
            if room.is_allowed_transition(room.state, new_state):
                room.state = new_state
            else:
                msg = _("Moving from %s to %s is not allowed.") % (
                    room.state,
                    new_state,
                )
                raise UserError(msg)

    def make_available(self):
        self.change_state("available")

    def make_closed(self):
        self.change_state("closed")

    def log_all_students(self):
        student_obj = self.env["hostel.student"]
        all_students = student_obj.search([])
        print("All Students: ", all_students)
        return True

    def update_room_no(self):
        self.ensure_one()
        self.room_no = "RM003"

    def find_room(self):
        domain = [
            "|",
            "&",
            ("room_no", "ilike", "RM"),
            ("hostel_id.name", "ilike", "main"),
            "&",
            ("room_no", "ilike", "101"),
            ("hostel_id.name", "ilike", "khartoum"),
        ]
        rooms = self.search(domain)
        print("FOUND ROOM: ", rooms)

    def filter_members(self):
        all_rooms = self.search([])
        filtered_rooms = self.rooms_with_multiply_members(all_rooms)
        print("ROOMS WITH MULTIPLY STUDENTS: ", filtered_rooms)
        return filtered_rooms

    @api.model
    def rooms_with_multiply_members(self, all_rooms):
        def predicate(room):
            return len(room.student_ids) > 1

        return all_rooms.filtered(predicate)

    @api.model
    def get_students_names(self, rooms):
        return rooms.mapped("student_ids.name")

    @api.model
    def sort_rooms_by_rent(self, rooms):
        return rooms.sorted(key="rent_amount", reverse=True)
