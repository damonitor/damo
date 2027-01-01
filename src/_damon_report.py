# SPDX-License-Identifier: GPL-2.0

"""
Contains core functions for DAMON report system control.
"""

import collections

import _damo_fmt_str
import _damon_sysfs

report_type_user_report = 'user_report'
report_type_access = 'access'
report_types = [
        report_type_user_report,
        report_type_access,
        ]

producer_state_on = "on"
producer_state_off = "off"
producer_state_submit = "submit"

producer_states = [
        producer_state_on,
        producer_state_off,
        producer_state_submit,
        ]

class Producer:
    state = None
    report_type = None
    addr_start = None
    addr_end = None
    freq = None

    def __init__(self, state, report_type, addr_start=None, addr_end=None,
                 freq=None):
        if not state in producer_states:
            raise Exception('unknown report producer state (%s)' % state)
        if state == producer_state_submit and \
                report_type != report_type_user_report:
            raise Exception('producer state %s for type %s is unsupported' %
                            (state, report_type))
        if not report_type in report_types:
            raise Exception('unknown report type (%s)' % report_type)
        if report_type == report_type_user_report and (
                addr_start is None or addr_end is None):
            raise Exception('invalid address range (%s, %s) for %s report type'
                            % (addr_start, addr_end, report_type))
        if freq is not None and report_type != report_type_access:
            raise Exception(
                    'freq is set for !access report type (%s)' % report_type)
        if report_type == report_type_access and freq is None:
            raise Exception('freq is unset for access report type')

        self.state = state
        self.report_type = report_type
        self.addr_start = _damo_fmt_str.text_to_bytes(addr_start)
        self.addr_end = _damo_fmt_str.text_to_bytes(addr_end)
        if freq is not None:
            self.freq = _damo_fmt_str.text_to_nr(freq)

    def to_str(self, raw):
        words = ['%s' % self.report_type]
        if self.report_type == report_type_user_report:
            words.append('address [%s, %s)' % (
                _damo_fmt_str.format_sz(self.addr_start, raw),
                _damo_fmt_str.format_sz(self.addr_end, raw)))
        elif self.report_type == report_type_access:
            words.append('freq %d' % self.freq)
        if self.state == producer_state_on:
            words.append('enabled')
        elif self.state == producer_state_off:
            words.append('disabled')
        return ' '.join(words)

    def to_kvpairs(self, raw=False):
        kv = collections.OrderedDict()
        kv['state'] = self.state
        kv['report_type'] = self.report_type
        if self.report_type == report_type_user_report:
            kv['addr_start'] = _damo_fmt_str.format_sz(self.addr_start, raw)
            kv['addr_end'] = _damo_fmt_str.format_sz(self.addr_end, raw)
        if self.report_type == report_type_access:
            kv['freq'] = _damo_fmt_str.format_nr(self.freq, raw)

def read_producers():
    return _damon_sysfs.current_report_producers()

def stop_producers():
    producers = read_producers()
    if len(producers) == 0:
        return None
    for producer in producers:
        producer.state = producer_state_off
    err = _damon_sysfs.update_report_producers(producers)
    if err is not None:
        return 'disabling producers fail (%s)' % err
    return None

def update_producers(producers):
    return _damon_sysfs.update_report_producers(producers)

def submit_report(producer_idx):
    return _damon_sysfs.submit_report(producer_idx)
