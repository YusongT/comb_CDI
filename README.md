# Updates
## CDI release : September 21
### List of updated inputs:
1. bjets:
 + EMTopoJets: submitted by Julian Schmoeckel on 21.09.18 for [cumulative](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/a3562d3670e25f2ce2bd79eadae4555e22e11da0) and [continuous](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/a368e076979f875b72a986987afdc5f9610e40ef) inputs (MV2c10 + DL1, FixedCutBEff + HybBEff)
 + VRTrackjets: submitted by Veronica Fabiani on 21.09.18 via e-mail. (obsolete)
 + VRTrackjets: re-submission by Veronica on 25.09.18, via inputs_CDI interface. (Comments: 1.Lowest pT bin is now 5-10 GeV, up to conveners to keep it or not. 2. Added systematic uncertainty related to pT mismodelling : "VR_trkjet_pt_mismodeling_B")
2. cjets: No Modifications
3. ljets: No Modifications

### Specific operations
1. Modified `inputs_CDI/convertInputsFile.py` in order to take into account that DL1 VRTrackjets were submitted by Veronica and that the inputs should not be converted from EMTopojets. 
2. Uploaded continuous inputs for VRTrackjets as submitted by Veronica per mail (see [commit](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/c3c1f40b48039cc7d1b0652720c899270de6d3df)).  
3. Submitted [c-jets](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/6e2bb19df486559beb0f771f3829315845445880) + [l-jets](https://gitlab.cern.ch/atlas-ftag-calibration/inputs_CDI/commit/7614ffb395e598427ebf9190bdbc0cc92cc705e3) from the archive of `archive/June2018`.
4. Modified extrapolation files in order to match the binning of DL1 VRTrackjets. The modification is the following, for each file in `CalibrationResults/analyses/2017-21-13TeV/extrap/extrap/*_b_*DL1_*VRtrackjets*`, took the first bin, copied pasted it at the beginning and replaced the binning `250<pt<600` by `100<pt<250`. See the [commit](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/commit/e17844962205f42b556162edece699c6db2d3cb7).
5. Final result can be downloaded via the [artifacts](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI/-/jobs/2194394/artifacts/browse/CalibrationResults/).
