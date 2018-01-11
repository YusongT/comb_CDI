# Central file for variable definitions
# This file is meant to be included in all scripts testing the submission of text inputs from the Calibration groups.
# author: Marko Stamenkovic (marko.stamenkovic@cern.ch)

# Import section
import os

# Define locations for test run, fetched for runTest.sh global variable definitions
class loc: pass
loc.ROOT = os.getenv('CDIROOT') + '/'
loc.TEST = os.getenv('CDITEST') + '/'
loc.TESTDATA = os.getenv('CDITESTDATA') + '/'
loc.BJETS = os.getenv('CDIBJETS') + '/'
loc.CJETS = os.getenv('CDICJETS') + '/'
loc.LJETS = os.getenv('CDILJETS') + '/'
loc.ROUTINES = os.getenv('CDIROUTINES') + '/'

# Define list of possibilities for the 
tagger = [  'MV2c10',
            'MV2c10mu',
            'MV2c10rnn',
            'DL1',
            'DL1mu',
            'DL1rnn',
            'MV2cl100_MV2c100',
        ]

WP = [ 'FixedCutBEff_60',
       'FixedCutBEff_70',
       'FixedCutBEff_77',
       'FixedCutBEff_85',
       'HybBEff_60',
       'HybBEff_70',
       'HybBEff_77',
       'HybBEff_85',
       'CTag_Tight',
       'CTag_Loose',
   ] 

algorithm = ['AntiKt4EMTopoJets',
             'AntiKt2PV0TrackJets',
             'AntiKtVR30Rmax4Rmin02TrackJets',
             'AntiKt4EMPFlowJets',
        ]

sample = ['ttbar_PDF',
          'ttbarC',
          'negative_tags',
          'negative_tag_Zjet',
        ]

flavour = ['bottom', 
           'charm', 
           'light']

testfile = {'bjet'   : 'bjet_test.txt',
            'cjet'   : 'cjet_test.txt',
            'negtag' : 'negtag_test.txt',
            'NegTagZjets' : 'NegTagZjets_test.txt',
            }
