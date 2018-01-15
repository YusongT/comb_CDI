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

#export ATLAS_LOCAL_ROOT_BASE=/cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase
#source ${ATLAS_LOCAL_ROOT_BASE}/user/atlasLocalSetup.sh
#setupATLAS
#lsetup git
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
set +e
if [ "$1" = "bjets" ]
then
    echo "git add $CDIBJETS/*.txt"
    git add $CDIBJETS/*.txt 
    echo "git commit -m 'bjets text input submission'"
    git commit -m "bjets text input sumbision"
    echo "git push origin master"
    git push origin master
elif [ "$1" = "cjets" ]
then
    echo "git add $CDICJETS/*.txt"
    git add $CDICJETS/*.txt 
    echo "git commit -m 'cjets text input submission'"
    git commit -m "cjets text input sumbision"
    echo "git push origin master"
    git push origin master

elif [ "$1" = "ljets" ]
then
    echo "git add $CDILJETS/*.txt"
    git add $CDILJETS/*.txt 
    echo "git commit -m 'ljets text input submission'"
    git commit -m "ljets text input sumbision"
    echo "git push origin master"
    git push origin master
fi


