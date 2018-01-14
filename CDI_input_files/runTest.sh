# Bash script to run tests on the text input files submitted by the Calibration groups

# Define location variables
export CDIROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

export CDITEST=$CDIROOT/test
export CDITESTDATA=$CDIROOT/testdata
export CDIBJETS=$CDIROOT/bjets/ttbar_pdf
export CDICJETS=$CDIROOT/cjets/ttbarC
export CDILJETS=$CDIROOT/ljets/negative_tags
export CDIROUTINES=$CDIROOT/routines

# Export PYTHONPATH
export PYTHONPATH=$PYTHONPATH:$CDITEST:$CDIROUTINES


