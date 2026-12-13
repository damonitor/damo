# SPDX-License-Identifier: GPL-2.0

"""
Update DAMON input parameters.
"""

import signal
import time

import _damo_fmt_str
import _damon
import _damon_report

def sighandler(signum, frame):
    print('\nsignal %s received' % signum)
    exit(0)

def main(args):
    _damon.ensure_root_permission()

    if args.repeat is None:
        count = 1
        delay_seconds = 0
    else:
        try:
            count = int(args.repeat[0])
            delay_seconds = _damo_fmt_str.text_to_sec(args.repeat[1])
        except Exception as e:
            print('--repeat parse fail (%s)' % e)

    if count == 0 or count < -1:
        return
    if count != 0:
        signal.signal(signal.SIGINT, sighandler)
        signal.signal(signal.SIGTERM, sighandler)
        print('Press Ctrl+C to stop')

    nr_submits = 0
    while True:
        err = _damon_report.submit_report(args.producer_idx)
        if err is not None:
            print(err)
            exit(1)
        nr_submits += 1
        if count != -1 and nr_submits >= count:
            break
        time.sleep(delay_seconds)

def set_argparser(parser):
    parser.description = 'Submit DAMON data attrtibute report'
    parser.add_argument('producer_idx', metavar='<producer index>', type=int,
                        help='producer to submit report for')
    parser.add_argument('--repeat', nargs=2,
                        metavar=('<count>, <delay in seconds>'),
                        help='repeat submissions; -1 for infinite count')
