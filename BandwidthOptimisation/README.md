# Bandwidth Optimisation
This package allows one to evaluate the optimal bandwidth for each jet-flavour. This is done by minimising a quantity called the risk, and is described in more detail in *document yet to be written*. 
This package is not fully automatic yet, and requires some manual work by the user. Please follow these instructions closely. 

For questions regarding this pacakage and technical details, please contact [Hayden Smith](mailto:hayden.smith@physics.ox.ac.uk)

# Steps to run this package

  + 1. In one terminal window, build a local CDI in the usual way as per the instructions in the main README. This will setup the RootCore environment needed to smooth the SFs.  
  + 2. Log into a new terminal window, source `setup.sh` to build a python environment to do the optimisation. 
  + 3. Go into the `BandwidthOptimisation` directory and type in the command line `run.py --plots False --optimise False`. This programme will first build the covariance matrices for each jet/WP SF for the DL1 tagger and plot them, along with their eigenvectors and eigenvalues. 
  + 4. Next, go back to your terminal window with the RootCore environment and go into the directory `comb_CDI/PostProcessingTools/scripts`.
  + 5. In `RUN_SMOOTHING.sh` change `shouldOptimise=0` to `shouldOptimise=1`. 
  + 6. Run the following command: `source RUN_SMOOTHING.sh ../../CalibrationResults/2017-21-13TeV-MC16-CDI.root 1 0.4 300`. This will run the executable `SmoothCDI` on the input CDI root file. After this has run, there should be a set of root files in this directory withthe name `optimiseBandwidth...`. This is what we need to find the optimal bandwidth.
  + 7. Go back to your terminal window with the python environment and run again `run.py --plots True --optimise True`. This will now plot the risk, the effective degrees of freedom, and the chi-square as a function of bandwidth from the root files we just generated. It will also output the optimal bandwidth for each scale factor set, which is calculated as the average of the optimal bandwidths for each jet-flavour WP.
  + 8. If you don't want the plots, then change the command to `run.py --plots False --optimise True`.

