# Setup script for validation 
# Only used for development purposes, will be integrated to build.sh
# Author: marko.stamenkovic@cern.ch

# Setup
source /home/haydensmith/python_2_setup.sh
setupATLAS
#rcSetup Base,2.3.35
asetup 21.2,AthAnalysis,latest

# Path resolver
export MYROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

