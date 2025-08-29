from odoo import http
from odoo.http import request, Response
import json

class DutyResumptionAPI(http.Controller):

    @http.route('/api/duty_resumptions', type='http', auth='public', methods=['GET'], csrf=False)
    def get_duty_resumptions(self, **kwargs):
        resumptions = request.env['employee.duty.resumption'].sudo().search([])
        data = []
        for res in resumptions:
            entries = [{
                "ssid": e.ssid,
                "InputValueId": e.input_value_id,
                "ScreenEntryValue": e.screen_entry_value,
            } for e in res.entry_ids]
            data.append({
                "Assignmentnumber": res.assignment_number,
                "EffectiveDate": str(res.effective_date),
                "elementEntryValues": entries
            })
        return Response(
            json.dumps({"status": "success", "data": data}, indent=4),
            content_type='application/json;charset=utf-8',
            status=200
        )
