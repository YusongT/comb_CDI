# Bash script to run tests on the text input files submitted by the Calibration groups

# Define location variables
export CDIROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

export CDITEST=$CDIROOT/test
export CDITESTDATA=$CDIROOT/testdata
export CDIBJETS=$CDIROOT/bjets
export CDICJETS=$CDIROOT/cjets
export CDILJETS=$CDIROOT/ljets
export CDIROUTINES=$CDIROOT/routines

# Export PYTHONPATH
export PYTHONPATH=$PYTHONPATH:$CDITEST:$CDIROUTINES


