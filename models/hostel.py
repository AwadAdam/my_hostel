from odoo import api, fields, models


class Hostel(models.Model):
    _name = "hostel.hostel"
    _description = "Information about hostel"
    _order = "id desc, name"
    _rec_name = "hostel_code"
    _rec_name_search = ["name", "hostel_code"]
    name = fields.Char(string="Hostel Name", required=True)
    hostel_code = fields.Char(string="Code", required=True)
    street = fields.Char("Street")
    street2 = fields.Char("Street2")
    zip = fields.Char("Zip", required=True)
    city = fields.Char("City")
    country_id = fields.Many2one("res.country", string="Country")
    state_id = fields.Many2one("res.country.state", string="State")

    phone = fields.Char(string="Phone", required=True)
    mobile = fields.Char(string="Mobile", required=True)
    email = fields.Char(string="Email")
    hostel_floors = fields.Integer(string="Total Floors")
    image = fields.Binary(string="Image")
    active = fields.Boolean(
        string="Active", default=True, help="Activate/Deactivate hostel record"
    )
    type = fields.Selection(
        [("male", "Boys"), ("female", "Girls"), ("common", "Common")],
        string="Type",
        help="Select hostel type",
        required=True,
        default="common",
    )
    other_information = fields.Text(
        string="Other Information", help="Enter other information about hostel"
    )
    description = fields.Html(
        string="Description", help="Enter description about hostel", translate=True
    )
    hostel_rating = fields.Float(
        string="Hostel Average Rating",
        help="Enter hostel rating",
        digits="Rating Value",
    )
    
    category_id = fields.Many2one(
        "hostel.categ", string="Category", ondelete="restrict", help="Select category"
    )

    api.depends("hostel_code")

    def _compute_display_name(self):
        for record in self:
            name = record.name
            if record.hostel_code:
                name = f"{name} ({record.hostel_code})"
            record.display_name = name

    @api.model
    def _refrencable_modles(self):
        models = self.env['ir.model'].search([
            ('field_id.name', '=', 'message_ids')
        ])
        return [(x.model, x.name) for x in models]
    
    ref_doc_id = fields.Reference(
        selection="_refrencable_modles",
        string="Reference Document",
    )