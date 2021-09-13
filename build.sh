#
# Do the quick test
#

echo "Setting up atlas"
#source $ATLAS_LOCAL_ROOT_BASE/user/atlasLocalSetup.sh
setupATLAS

asetup AnalysisBase, 21.2.158, here
mkdir build
cd build
cmake ..
make
source x*/setup.sh 

###########################
echo "Doing the actual fitting now"
cd ..
cd CalibrationResults
rm -rf *.html
rm -rf *.tar.gz
rm -rf analyses/2017-21-13TeV/stat_covariance_matrices*

python analyses/2017-21-13TeV/build_stat_covariance_matrix.py

# Always run from the CalibrationResults directory!!
source scripts/runall.sh
cd ..
