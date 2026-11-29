# SPDX-License-Identifier: GPL-2.0

"""
Contains core functions for DAMON report system control.
"""

import _damo_fmt_str
import _damon

damon_report_state_on = "on"
damon_report_state_off = "off"
damon_report_state_submit = "submit"

damon_report_states = [
        damon_report_state_on,
        damon_report_state_off,
        damon_report_state_submit,
        ]

class ReportProducer:
    state = None
    report_type = None
    addr_start = None
    addr_end = None

    def __init__(self, state, report_type, addr_start=None, addr_end=None):
        if not state in damon_report_states:
            raise Exception('unknown report producer state (%s)' % state)
        if state == damon_report_state_submit and \
                report_type != _damon.damon_report_type_user_report:
            raise Exception('producer state %s for type %s is unsupported' %
                            (state, report_type))
        if not report_type in _damon.damon_report_types:
            raise Exception('unknown report type (%s)' % report_type)

        self.state = state
        self.report_type = report_type
        self.addr_start = _damo_fmt_str.text_to_bytes(addr_start)
        self.addr_end = _damo_fmt_str.text_to_bytes(addr_end)
