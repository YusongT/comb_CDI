# Script to test the submitted inputs w.r.t to the flavour jets submitted
# author: Marko Stamenkovic (marko.stamenkovic@cern.ch)

# Import section
from routines.submission import loc
from routines.test import runTest
import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument('--bjets', action = 'store_true')
parser.add_argument('--cjets', action = 'store_true')
parser.add_argument('--ljets', action = 'store_true')
parser.add_argument('--all', action = 'store_true')

args = parser.parse_args()

if args.all:
    args.bjets = True
    args.cjets = True
    args.ljets = True

if args.bjets:
    result = runTest(loc.BJETS)
    if not result:
        sys.exit("Test failed")

if args.cjets:
    result = runTest(loc.BJETS)
    if not result:
        sys.exit("Test failed")

if args.ljets:
    result = runTest(loc.LJETS)
    if not result:
        sys.exit("Test failed")
