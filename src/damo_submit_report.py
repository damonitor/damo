# SPDX-License-Identifier: GPL-2.0

"""
Update DAMON input parameters.
"""

import _damon
import _damon_report

def main(args):
    _damon.ensure_root_and_initialized(args)
    err = _damon_report.submit_report(args.producer_idx)
    if err is not None:
        print(err)
        exit(1)

def set_argparser(parser):
    parser.description = 'Submit DAMON data attrtibute report'
    parser.add_argument('producer_idx', metavar='<producer index>', type=int,
                        help='producer to submit report for')
