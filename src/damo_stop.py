# SPDX-License-Identifier: GPL-2.0

"""
Stop DAMON.
"""

import _damon
import _damon_args
import _damon_report

def main(args):
    _damon.ensure_root_and_initialized(args, load_sysinfo=False)

    running_kdamond_idxs = _damon.running_kdamond_idxs()
    if len(running_kdamond_idxs) == 0:
        print('DAMON is not turned on')
        exit(1)

    err = _damon.turn_damon_off(running_kdamond_idxs)
    if err:
        print('DAMON turn off failed (%s)' % err)
        exit(1)
    err = _damon_report.stop_producers()
    if err is not None:
        print('DAMON report producers removal fail (%s)' % err)
        exit(1)

def set_argparser(parser):
    _damon_args.add_interface_debug_args(parser)
    parser.description = 'Stop DAMON'
    return parser
