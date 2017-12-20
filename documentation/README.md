# Documentation for the combination of analyses from Calibration group 
## Contact
For any inquiries, contact [marko.stamenkovic@cern.ch](mailto:marko.stamenkovic@cern.ch).

## Content

The present repertory contains documentations related to the combination of calibration analyses and their processing into a flavour tagging Calibration Data Interface (CDI) available for physicist in their analysis. 

1. Migration from Github to Gitlab

## 1. Migration from Github to Gitlab

The project was first held on [Github](https://github.com/AtlasBID) and maintained by [Gordon Watts](mailto:gwatts@uw.edu) and [Andrea Coccaro](mailto:coccaro@cern.ch). In order to centralise the flavour tagging calibration effort, it was decided to bring back the project to the [atlas-ftag-calibration/comb_CDI](https://gitlab.cern.ch/atlas-ftag-calibration/comb_CDI). 

The step by step procedure goes as follow:

1. Copy the repertories.
2. Temporary keep `cppunit` and `TestPolicy` directories. These will be replaced by the Atlas one on lxplus.
3. Rename `NPandSmoothingTools` in `PostProcessingTools`
4. Replace every occurrences of 3) in `CalibrationResults` and in `PostProcessingTools`
5. Check if results are correct by running `source build.sh` in root directory (especially have a closer look at the tests and if they are all passed).


