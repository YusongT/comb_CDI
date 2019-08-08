#
# Do the quick test
#

echo "Setting up atlas"
#source $ATLAS_LOCAL_ROOT_BASE/user/atlasLocalSetup.sh
#ATLAS_LOCAL_ROOT_BASE='/cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase'
#source ${ATLAS_LOCAL_ROOT_BASE}/user/atlasLocalSetup.sh

setupATLAS
#lsetup "lcgenv -p LCG_91 x86_64-slc6-gcc7-opt rootpy"

echo "Setting up the Base release"
rcSetup Base,2.3.35 #$RELEASE

# Everything is checked out in the following locations by
# the build robot.
# Combination
# CalibrationResults
# TestPolicy
# cppunit

###########################

#echo "Doing setup and build"
rc find_packages
rc compile

rc test_ut --package Combination

###########################
#echo "Doing the actual fitting now"
#cd CalibrationResults
#source run.sh
#mv 2017-21-13TeV-MC16-CDI_smooth.root 2017-21-13TeV-MC16-CDI_pt_ave_accurate_0.74.root
#rm -rf *.html
#rm -rf *.tar.gz

# Always run from the CalibrationResults directory!!
#source scripts/runall.sh
#cd ..
