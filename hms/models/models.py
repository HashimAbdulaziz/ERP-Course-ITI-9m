from odoo import models, fields, api
from odoo.exceptions import ValidationError

import re
from datetime import date


class HmsPatient(models.Model):
    _name = "hms.patient"
    _description = "Hospital Patient Record"

    _rec_name = "first_name"

    first_name = fields.Char(string="First Name", required=True)
    last_name = fields.Char(string="Last Name", required=True)
    birth_date = fields.Date(string="Birth Date")
    history = fields.Html(string="History")
    cr_ratio = fields.Float(string="CR Ratio")
    blood_type = fields.Selection([("A", "A"), ("B", "B"), ("AB", "AB"), ("O", "O")], string="Blood Type")
    pcr = fields.Boolean(string="PCR")
    image = fields.Image(string="Image")
    address = fields.Text(string="Address")

    age = fields.Integer(string="Age", compute="_compute_age")

    @api.depends("birth_date")
    def _compute_age(self):
        for record in self:
            if record.birth_date:
                record.age = date.today().year - record.birth_date.year
            else:
                record.age = 0

    # Many patients : One department
    department_id = fields.Many2one("hms.department", string="Department")

    # Many patients : Many doctors
    doctor_ids = fields.Many2many("hms.doctor", string="Doctors")

    department_capacity = fields.Integer(
        related="department_id.capacity",
        string="Department Capacity",
        readonly=True,
    )

    state = fields.Selection(
        [
            ("undetermined", "Undetermined"),
            ("good", "Good"),
            ("fair", "Fair"),
            ("serious", "Serious"),
        ],
        string="State",
        default="undetermined",
    )

    @api.onchange("age")
    def _onchange_age(self):

        for record in self:
            if record.age and record.age < 30:
                record.pcr = True
                return {
                    "warning": {
                        "title": "PCR Requirement Notice",
                        "message": "The PCR has been checked and the patient is under 30 years old.",
                    }
                }

    email = fields.Char(string="Email", required=True)

    _sql_constraints = [("unique_patient_email", "UNIQUE (email)", "This email used before")]

    @api.constrains("email")
    def _check_email(self):
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

        for record in self:
            if not re.fullmatch(pattern, record.email):
                raise ValidationError(f"Not Valid Email: {record.email}")

    @api.depends("first_name", "last_name")
    def _compute_display_name(self):
        for record in self:
            first = record.first_name or ""
            last = record.last_name or ""

            record.display_name = f"{first} {last}".strip()


class HmsDepartment(models.Model):
    _name = "hms.department"
    _description = "Hospital Department Record"

    name = fields.Char(string="Department Name", required=True)
    capacity = fields.Integer(string="Capacity")
    is_opened = fields.Boolean(string="Open")

    # One department : Many patients
    patient_ids = fields.One2many("hms.patient", "department_id", string="Patients")


class HmsDoctor(models.Model):
    _name = "hms.doctor"
    _description = "Hospital Doctor Record"
    _rec_name = "first_name"

    first_name = fields.Char(string="First Name", required=True)
    last_name = fields.Char(string="Last Name", required=True)
    image = fields.Image(string="Image")


class CrmCustomerInherit(models.Model):
    _inherit = "res.partner"

    related_patient_id = fields.Many2one("hms.patient", string="Related Patient")

    def unlink(self):
        for record in self:
            if record.related_patient_id:
                raise ValidationError("You cannot delete a customer that is linked to a hospital patient.")

        return super().unlink()

    @api.constrains("related_patient_id")
    def _check_patient_email(self):
        for record in self:
            if record.related_patient_id and record.related_patient_id.email:
                existing_customer = self.env["res.partner"].search(
                    [
                        ("email", "=", record.related_patient_id.email),
                        ("id", "!=", record.id),
                    ]
                )

                if existing_customer:
                    raise ValidationError(
                        "You cannot link this patient. Their email is already used by another customer!"
                    )
