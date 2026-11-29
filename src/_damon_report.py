# SPDX-License-Identifier: GPL-2.0

"""
Contains core functions for DAMON report system control.
"""

import _damo_fmt_str
import _damon

class ReportProducer:
    report_type = None
    addr_start = None
    addr_end = None

    def __init__(self, report_type, addr_start=None, addr_end=None):
        if not report_type in _damon.damon_report_types:
            raise Exception('unknown report type (%s)' % report_type)
        self.report_type = report_type
        self.addr_start = _damo_fmt_str.text_to_bytes(addr_start)
        self.addr_end = _damo_fmt_str.text_to_bytes(addr_end)
