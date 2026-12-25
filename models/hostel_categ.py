from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HostelCateg(models.Model):
    _name = "hostel.categ"
    _parent_store = True
    _parent_name = "parent_id"
    _description = "Hostel Category"

    name = fields.Char(string="Category Name", required=True)
    parent_id = fields.Many2one(
        "hostel.categ", string="Parent Category", ondelete="restrict", index=True
    )
    parent_path = fields.Char(index=True, unaccent=False)
    child_ids = fields.One2many("hostel.categ", "parent_id", string="Child Categories")
    categ_ids = fields.One2many(
        'hostel.hostel',
        'category_id',
        string="Category"
    )
    @api.constrains("parent_id")
    def _check_hierarchy(self):
        if not self._check_recursion():
            raise ValidationError("You cannot create recursive categories.")

    
    def create_categories(self):
        categ1 = {
            "name": "Child Category 1",
            }
        categ2 = {
            "name": "Child Category 2"
            }

        parent_category_val = {
            "name": "parent category",
            "child_ids": [
                (0, 0, categ1),
                (0, 0, categ2),
            ],
        }

        record = self.env["hostel.categ"].create(parent_category_val)
        return record
