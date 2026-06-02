from odoo import models, fields, api


class HmsPatient(models.Model):
    _name = "hms.patient"
    _description = "Hospital Patient Record"

    first_name = fields.Char(string="First Name", required=True)
    last_name = fields.Char(string="Last Name", required=True)
    birth_date = fields.Date(string="Birth Date")
    history = fields.Html(string="History")
    cr_ratio = fields.Float(string="CR Ratio")
    blood_type = fields.Selection(
        [("A", "A"), ("B", "B"), ("AB", "AB"), ("O", "O")], string="Blood Type"
    )
    pcr = fields.Boolean(string="PCR")
    image = fields.Image(string="Image")
    address = fields.Text(string="Address")
    age = fields.Integer(string="Age")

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
