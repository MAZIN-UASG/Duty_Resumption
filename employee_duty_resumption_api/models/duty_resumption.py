from odoo import models, fields

class EmployeeDutyResumption(models.Model):
    _name = 'employee.duty.resumption'
    _description = 'Employee Duty Resumption'

    assignment_number = fields.Char(string="Assignment Number", required=True)
    effective_date = fields.Date(string="Effective Date", required=True)
    entry_ids = fields.One2many('employee.duty.resumption.entry', 'resumption_id', string="Entry Values")


class EmployeeDutyResumptionEntry(models.Model):
    _name = 'employee.duty.resumption.entry'
    _description = 'Employee Duty Resumption Entry'

    resumption_id = fields.Many2one('employee.duty.resumption', string="Duty Resumption", ondelete="cascade")
    ssid = fields.Char(string="SSID")
    input_value_id = fields.Char(string="Input Value ID")
    screen_entry_value = fields.Char(string="Screen Entry Value")
