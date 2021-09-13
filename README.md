# Description
Framework to build the CDI file that will be officially released on cvmfs at each iterations of the FTAG group. 

The framework is directly linked to [inputs_CDI](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI) via an automated Gitlab CI pipeline. Text inputs are submitted by calibration groups directly on `inputs_CDI` and are then pushed to this framework (`comb_CDI`). Each text inputs (cumulative or continuous) will trigger an automated build of the CDI file that can then be saved in Gitlab artifacts. This way, every CDI file can be traced via the commit that triggered the pipeline as well as the artifacts used to upload the official CDI file to cvmfs. 

CDI contacts: [Andrea Coccaro](mailto:andrea.coccaro@cern.ch) and [Marko Stamenkovic](mailto:marko.stamenkovic@cern.ch) (for any questions related to this Gitlab page). 

# Setting up the framework
Building a local version of the CDI file is made possible by following this set of instructions.

First, clone the current repository in your local working directory.
```
git clone https://:@gitlab.cern.ch:8443/atlas-ftag-calibration/comb_CDI.git
cd comb_CDI
```
Then, in order to trigger a build of the CDI file, use the following shell script (every main steps of the CDI build are stored in the script).
```
source build.sh
```
In ~30 minutes, the CDI build should be completed. The final CDI file can be found in `CalibrationResults`. 
```
comb_CDI/CalibrationResults/2020-21-13TeV-MC16-CDI.root
```
and
```
comb_CDI/CalibrationResults/2020-21-13TeV-MC16-CDI_smooth.root
```

## Text inputs and configuation file
Text inputs (in 2018) are divided per jet flavour (bottom, charm, light). They can be found under the following repositories:
```
comb_CDI/CalibrationResults/analyses/2017-21-13TeV/bjets
comb_CDI/CalibrationResults/analyses/2017-21-13TeV/cjets
comb_CDI/CalibrationResults/analyses/2017-21-13TeV/ljets
```
The configuration file used to setup the CDI framework is stored at the following path:
```
comb_CDI/CalibrationResults/analyses/2017-21-13TeV/2017-21-13TeV.py
```
It contains every informations relevant to build the CDI file. 

## Smoothing procedure
The smoothing procedure is applied as an extra step once the non-smoothed CDI file is built. The relevant packages for the smoothing procedure can be found under:
```
comb_CDI/PostProcessingTools/
```

# Updates
## CDI release : September 21
Jira ticket [AFT-378](https://its.cern.ch/jira/browse/AFT-378)
### List of updated inputs:
1. bjets:
 + EMTopoJets: submitted by Julian Schmoeckel on 21.09.18 for [cumulative](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/a3562d3670e25f2ce2bd79eadae4555e22e11da0) and [continuous](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/a368e076979f875b72a986987afdc5f9610e40ef) inputs (MV2c10 + DL1, FixedCutBEff + HybBEff)
 + VRTrackjets: submitted by Veronica Fabiani on 21.09.18 via e-mail. (obsolete)
 + VRTrackjets: re-submission by Veronica on 25.09.18, via inputs_CDI interface. (Comments: 1.Lowest pT bin is now 5-10 GeV, up to conveners to keep it or not. 2. Added systematic uncertainty related to pT mismodelling : "VR_trkjet_pt_mismodeling_B")
2. cjets:
 + New TopoJets inputs with new binning (`65 < pt < 140` to `140 < pt < 250`) [Gitlab Commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/0b8fe39facbce67206cb6ce1c4f779e2cc9e87a7)
 + New VRtrackjets inputs. Only for `FixedCutBEff`. The `HybBEff` were added manually as a copy of `FixedCutBEff` where the naming was changed inside the files. The files are expected to have the same content in the pT range of the calibrations.
 + New continuous inputs [Gitlab commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/06853bca5d00ba64df07bfcc6e1e34945673155e)
3. ljets: New TopoJets + VRTrackJets inputs [Gitlab commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/d43804883ced334b1bc7adfb5e8788949ef89981) + [Continuous](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/f3f7e075b96f9fad78b9d44c1402ec3970d9a8a8)

### Specific operations
1. Modified `inputs_CDI/convertInputsFile.py` in order to take into account that DL1 VRTrackjets were submitted by Veronica and that the inputs should not be converted from EMTopojets. 
2. Uploaded continuous inputs for VRTrackjets as submitted by Veronica per mail (see [commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/c3c1f40b48039cc7d1b0652720c899270de6d3df)).  
3. Submitted [c-jets](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/6e2bb19df486559beb0f771f3829315845445880) + [l-jets](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/7614ffb395e598427ebf9190bdbc0cc92cc705e3) from the archive of `archive/June2018`.
4. Modified extrapolation files in order to match the binning of DL1 VRTrackjets. The modification is the following, for each file in `CalibrationResults/analyses/2017-21-13TeV/extrap/extrap/*_b_*DL1_*VRtrackjets*`, took the first bin, copied pasted it at the beginning and replaced the binning `250<pt<600` by `100<pt<250`. See the [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/e17844962205f42b556162edece699c6db2d3cb7).
5. Fixed a bug in the submission script concerning c-jets [Gitlab Commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/fb40f1d7dbfcd0fc91da686f84cce94633c5b681)
6. Timothee fixed the naming for the inputed files [Gitlab Commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/e73f430f97fefccfded514c23278007f856047e0) NOTE: the meta-data working point are wrong for some files, this is not a problem as the working points are fetched from the efficiency maps.
7. Generated `HybBEff` calibration from the `FixedCutBEff` (copy) for charm VRTrackJets. [Gitlab Commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/2a52fb6e8b44643491624265c14ce7a394f82ac8)
8. Modified the binning of the extrapolations for charm-jets and tau calibrations. Details: In extrapoaltion calibrations for TopoJets (VRTrackJets have the same binning as before), removed bin `65 < pt < 140`, replaced `140 < pt < 300` by `140 < pt < 250`, replaced `300 < pt < 500` by `250 < pt < 500`. This has been done for TopoJets, PFlowJets, Trackjets. [Gitlab Commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/1f403eb2e40b0e15f1aee88917a966d4be23a915). 
9. Temporary result can be downloaded via the [artifacts](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/2232957/artifacts/browse).
10. Waiting for submission of continuous map for final CDI file build. 

# CDI file releases, pipelines and commits
+ February (09.02.18): [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/dc255267197722444dd7205d958adad013e1c5fe) and corresponding [artifcats](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/994163/artifacts/browse)
+ May (04.05.18) : [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/d833c6bda3ca4c4d29162a7e5a7f68b56213834f/pipelines?ref=master) and CDI manually uploaded
+ June (24.06.18): [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/3ada2dc2dd534941cf43d4820b17c7cb2012d579) and corresponding [artifacts](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/1644580/artifacts/browse)
+ June (29.06.18): [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/acedbf90125da773c482bc7a1699bb98479f2541) and corresponding [arttifacts](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/1678723/artifacts/browse)
+ October (15.10.18) - non-official CDI release for SUSY group: [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/f44612b49926fa1e0b33ed208fd38476b1fd1e34/pipelines?ref=master) and corresponding [arttifacts](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/1678723/artifacts/brows://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/2284908/artifacts/browse)
+ October (15.10.18) - Official CDI release: [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/283f6baf9561666a83477ecf34fb752ba49a0c41) and corresponding [arttifacts](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/2339711/artifacts/browse)

## How to reproduce the CDI file locally
You need to checkout the commit number in your local copy of `comb_CDI`. 
Example for 29.06.18 June CDI file, the commit number is `acedbf90`
```
git checkout acedbf90
```
This will check you out the framework used to produce the CDI file. 

## Validation via plots
## Overlay two different CDI files
Script to validate the CDI file are contained in:
```
comb_CDI/Validation/validation.py
```
Usage:
```
cd Validation   # Scripts dont work outside of Validation
source setup.sh
python Validation/validation.py
    --CDI October2018 June2018 May2018 (and/or others)
    --tagger MV2c10 DL1 (and/or others)
    --jets AntiKt4EMTopoJets AntiKtVR30Rmax4Rmin02TrackJets  (and/or others)
    --wp FixedCutBEff_70 FixedCutBEff_77 (and/or others)
    --flavour B C Light (and/or others)
    --SF default_SF  # Default SF, can also use specific SFs such as ttbar_PDF or other provided (see CDI for more info)
    --object result  # Can also plot unique systematic variations / or 'all' to plot every (SF + each systs) in the CDI file 
    --extrapolation  # Add extrapolation to the SFs
    --batch # Not drawing the plots (X11 forwarding) but just saving them
```
Plots all the different combinations with a comparison of the CDI files indicated.
## Plot smoothed SFs + unsmoothed SFs
Script to plot the smoothed + unsmoothed SFs:
```
comb_CDI/Validation/all_plots.py
```
Usage:
```
cd Validation
source setup.sh
python all_plots.py
    --batch # Not drawing the plots (X11 forwarding) but just saving them
# Currently only plotting:
#   MV2c10 / DL1
#   AntiKt4EMTopoJets AntiKtVR30Rmax4Rmin02TrackJets  (other jet collections are copies of AntiKt4EMTopoJets)
#   FixedCutBEff_60 FixedCutBEff_70 FixedCutBEff_77 FixedCutBEff_85
#   B C Light flavours
# Please override script to add elements to be plotted (pretty straighforward)
```
## Plot ratio of efficiency maps between ref CDI and dev CDI
Script to plot ratio of efficiency maps from one release to the other
```
comb_CDI/Validation/compare_eff_maps_diff_CDI.py
```
Usage:
```
cd Validation
source setup.sh
python compare_eff_maps_diff_CDI.py
    --dev October2018 (or June2018, May2018, February2018)
    --ref October2018 (or June2018, May2018, February2018)
    --batch # Not drawing the plots (X11 forwarding) but just saving them
```
Script plots all ratio of efficiency maps for CalibrationBinned maps and fine maps. Script tries to run on all DSID's, please override DSIDs if needed.

## Plot correlation matrices
Script to plot correlation matices between two b-tagging settings. For detailed information please refer to this [slides](https://indico.cern.ch/event/1015461/contributions/4261710/attachments/2203468/3727697/20210308_ftag_followup.pdf)

Usage:

```
cd Validation/correlation_matrix
root -b "getAllCorrelation.C(\"2020-21-13TeV-MC16-CDI.root\", \"AntiKt4EMPFlowJets_BTagging201903\", \"DL1r\",\"2020-21-13TeV-MC16-CDI.root\", \"AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903\", \"DL1r\")"
root -b "rankOriUncByCorrelationMatAll.C(\"2020-21-13TeV-MC16-CDI.root\", \"AntiKt4EMPFlowJets_BTagging201903\", \"DL1r\",\"2020-21-13TeV-MC16-CDI.root\", \"AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903\", \"DL1r\")"
```
In example above:
- getAllCorrelation.C produces correlation matrix of PFlowJets vs. VRTrackJets for B,C,T,Light flavour and 4 working point.
- rankOriUncByCorrelationMatAll.C will find the uncertainty that contribute to the correlation matrix the most and will produce this single uncertainty correlation matrix of PFlowJets vs. VRTrackJets. Also, it produces the uncertainty vs. pt plot for this selected uncertainty.

All plots will be stored in Validation/plots/correlation_matrix

# Extracting informations from a CDI file
1. Setting up the environment containing `Analysis::CalibrationDataHistogramContainer`
```
# Possibility 1: setup using RootCore
# In command line
setupATLAS
rcSetup Base,2.3.35
rc find_packages
rc compile

# In python script
rootCore_import_result = ROOT.gROOT.Macro('$ROOTCOREDIR/scripts/load_packages.C')
if rootCore_import_result != 0 and rootCore_import_result!=1:
    print "Couldn't import RootCore packages"
else:
    from ROOT.Analysis import CalibrationDataHistogramContainer

# Possibility 2: setup using Athena
setupATLAS
asetup AthAnalysis,21.2.38
# Directly in python scripts
import ROOT
ROOT.xAOD.Init().ignore()
from ROOT.Analysis import CalibrationDataHistogramContainer
```
2. Overriding class methods to read CDI file easily
```
# In python script
import ROOT
def GetKeyNames(self, path = "", key = ""):  # Method to retrieve name of available objects in CDI
    if path:
        self.cd(path)
    return [key.GetName() for key in ROOT.gDirectory.GetListOfKeys()] # Method to retreive object with specific path + name in CDI file
def GetKeyObject(self, path = "", key = ""):
    if path:
        self.cd(path)
    return ROOT.gDirectory.Get(key)
ROOT.TFile.GetKeyNames = GetKeyNames
ROOT.TFile.GetKeyObject = GetKeyObject

def getitem(self, key): # Override CalibrationDataHistogramContainer in order to use it as object['name']
    return self.GetValue(key)
ROOT.TMap.__getitem__ = getitem
ROOT.Analysis.CalibrationDataHistogramContainer.__getitem__ = getitem

# In __main__
    # Example on how to open a CDI file and read informations from it
    f = ROOT.TFile('path/to/cdi/file', 'READ')
    container = f.GetKeyObject('MV2c10/AntiKt4EMTopoJets/FixedCutBEff_70/B/', 'default_SF')
    sf = container['result'] # Contains the SF TH2 binned in pt - eta (need to project it one 1D to get SFs plots in 0 < abs(eta) < 2.5)
    tot_sys = container['systematics'] # Contains total systematic uncertainty - TH2 binned in pt - eta
    extrap = container['extrapolation'] # Contains few bins of the extrapolation 
```

# Using variable bandwidths for jet flavours and jet collections
The user must now set three bandwidth values, in addition to the poylnomial order and number of smothed pT bins, in the function `make_smooth()` in `CalibrationResults/analyses/2017-21-13TeV/2017-21-13TeV.py`. These three bandwidths correspond to the bandwidth that is used to smooth B, C, and Light jets, respectively. For example, this might look like:
```
make_smooth("MC16","1","0.5","0.5","0.5","300")
```
where "1" is the polynomial order and "300" is the number of smoothed pT bins. The three "0.5" are the bandwidths used to smooth B, C, and Light jet SFs. 

However, these bandwidth values are only used to smooth calibrations with the PFlow jet collection. Calibrations made with the EMTopo jet collection are hardcoded to use a bandwidth of 0.4 which is to ensure that these calibrations, which are present in previous CDI recommendations, are unchanged.  
