# Script to store utils

import os
import collections
import ROOT

cvmfs_path = '/cvmfs/atlas.cern.ch/repo/sw/database/GroupData/xAODBTaggingEfficiency/13TeV/'
local_path = os.getenv('MYROOT').replace('Validation','') + '/' + 'CalibrationResults' + '/'

CDI_files = collections.OrderedDict()
CDI_files['CustomCDI']             = ['2020-21-13TeV-MC16-CDI_smooth.root', ROOT.kGreen+3, 3001, 0.7, '36fb^{-1}']
CDI_files['October2019']       = ['2019-21-13TeV-MC16-CDI-2019-10-07_v1.root', ROOT.kRed+1, 3353, 0.7, '36fb^{-1}']
CDI_files['October2018']       = ['2017-21-13TeV-MC16-CDI-2018-10-19_v1.root', ROOT.kRed+1, 3353, 0.7, '36fb^{-1}']
CDI_files['May2018']           = ['2017-21-13TeV-MC16-CDI-2018-05-04_v1.root', ROOT.kGray+2, 3335, 0.4, '36fb^{-1}']
CDI_files['June2018']          = ['2017-21-13TeV-MC16-CDI-2018-06-29_v1.root', ROOT.kAzure+4, 3357, 0.5, '36fb^{-1}']
CDI_files['June2018-obsolete'] = ['2017-21-13TeV-MC16-CDI-2018-06-24_v1.root', ROOT.kAzure - 2, 3357,0.5,'36fb^{-1}']
CDI_files['February2018']      = ['2017-21-13TeV-MC16-CDI-2018-02-09_v1.root', ROOT.kBlack, 3375,0.5, '36fb^{-1}']


