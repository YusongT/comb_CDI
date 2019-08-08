# Script to setup the working environment AFT-440
# 
# authors: Marko Stamenkovic (marko.stamenkovic@cern.ch) (contact)
source /home/haydensmith/python_2_setup.sh
setupATLAS
asetup AthAnalysis,21.2.38
#lsetup "lcgenv -p LCG_91 x86_64-slc6-gcc7-opt rootpy" 

#rcSetup Base,2.3.35
#rc find_packages
#rc compile