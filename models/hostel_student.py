from odoo import api, fields, models
from datetime import timedelta


class HostelStudent(models.Model):
    _name = "hostel.student"
    _description = "hostel Student"
    _inherits = {'res.partner':'partner_id'}
    gender = fields.Selection(
        [
            ("male", "Male"),
            ("female", "Female"),
            ("other", "Other"),
        ],
        string="Gender",
        help="Student Gender",
    )
    active = fields.Boolean(
        "Active", default=True, help="Activate/Deactivate student record"
    )
    room_id = fields.Many2one(
        "hostel.room",
        string="Room",
        ondelete="restrict",
        help="Select room for this student",
    )
    hostel_id = fields.Many2one(
        "hostel.hostel",
        related="room_id.hostel_id",
        string="Hostel",
        ondelete="restrict",
        help="Select hostel for this student",
    )

    adimmsion_date = fields.Date(
        string="Admission Date",
        default=fields.Datetime.today,
        help="Enter student admission date",
    )
    discharge_date = fields.Date(
        string="Discharge Date",
        help="Enter student discharge date",
    )
    duration = fields.Integer(
        string="Duration (Days)",
        compute="_compute_check_duration",
        inverse="_inverse_duration",
        help="Enter duration of stay in living",
    )

    partner_id = fields.Many2one("res.partner", ondelete="cascade")

    @api.depends("adimmsion_date", "discharge_date")
    def _compute_check_duration(self):
        for rec in self:
            if rec.adimmsion_date and rec.discharge_date:
                rec.duration = (rec.discharge_date - rec.adimmsion_date).days

    def _inverse_duration(self):
        for stu in self:
            if stu.adimmsion_date and stu.duration:
                duration = (stu.discharge_date - stu.adimmsion_date).days
                if duration != stu.duration:
                    stu.discharge_date = (
                        stu.adimmsion_date + timedelta(days=stu.duration)
                    ).strftime("%Y-%m-%d")
