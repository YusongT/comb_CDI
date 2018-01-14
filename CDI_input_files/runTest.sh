#!/bin/bash 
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

if [ "$1" = "bjets" ]
then
    echo "git pull origin master"
    git pull origin master
    args='--bjets'
elif [ "$1" = "cjets" ]
then
    echo "git pull origin master"
    git pull origin master
    args='--cjets'
elif [ "$1" = "ljets" ]
then
    echo "git pull origin master"
    git pull origin master
    args='--ljets'
elif [ "$1" = "all" ]
then
    args='--all'
else
    echo "Error: unrecognised arguments."
    echo "Valid arguments are [bjets,cjets,ljets,all]"
    echo "Example: ./runTest.sh bjets"
    args=''
fi
echo "python test/checkInputs.py $args"
set -e
python test/checkInputs.py $args

