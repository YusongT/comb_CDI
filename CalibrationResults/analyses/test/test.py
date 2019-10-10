#
# This file runs the fitting for the b-tag combination. Uses a slightly functional syntax to track files
# through out the system.
#
# The system is intelligent about how it deals with file dates - so it won't re-run if the inputs are older than the
# outputs. However, it doesn't currently detect when an executable has been updated - so it will fail to run in those
# circumstances.
#

#
# Important imports to get things off the ground.
#

from files import files
from sfObject import sfObject

title = "My own test CDI"
name = "test_CDI"
description = "My own test CDI"

#
# Legal taggers. These will be used lower down to filter out the inputs to make sure
# we are dealing only with what we want to deal with.
#

taggers = [
#60%
    ["MV2c10",    "FixedCutBEff_60"],
#    ["MV2c10mu",  "FixedCutBEff_60"],
#    ["MV2c10rnn", "FixedCutBEff_60"],
    ["DL1",       "FixedCutBEff_60"],
#    ["DL1mu",     "FixedCutBEff_60"],
#    ["DL1rnn",    "FixedCutBEff_60"],
#    ["MV2r",      "FixedCutBEff_60"],
#    ["MV2rmu",    "FixedCutBEff_60"],
#    ["DL1r",      "FixedCutBEff_60"],
#    ["DL1rmu",    "FixedCutBEff_60"],
#    ["MV2c10",    "HybBEff_60"],
#    ["MV2c10mu",  "HybBEff_60"],
#    ["MV2c10rnn", "HybBEff_60"],
#    ["DL1",       "HybBEff_60"],
#    ["DL1mu",     "HybBEff_60"],
#    ["DL1rnn",    "HybBEff_60"],
#    ["MV2r",      "HybBEff_60"],
#    ["MV2rmu",    "HybBEff_60"],
#    ["DL1r",      "HybBEff_60"],
#    ["DL1rmu",    "HybBEff_60"],
#70%
    ["MV2c10",    "FixedCutBEff_70"],
#    ["MV2c10mu",  "FixedCutBEff_70"],
#    ["MV2c10rnn", "FixedCutBEff_70"],
    ["DL1",       "FixedCutBEff_70"],
#    ["DL1mu",     "FixedCutBEff_70"],
#    ["DL1rnn",    "FixedCutBEff_70"],
#    ["MV2r",      "FixedCutBEff_70"],
#    ["MV2rmu",    "FixedCutBEff_70"],
#    ["DL1r",      "FixedCutBEff_70"],
#    ["DL1rmu",    "FixedCutBEff_70"],
#    ["MV2c10",    "HybBEff_70"],
#    ["MV2c10mu",  "HybBEff_70"],
#    ["MV2c10rnn", "HybBEff_70"],
#    ["DL1",       "HybBEff_70"],
#    ["DL1mu",     "HybBEff_70"],
#    ["DL1rnn",    "HybBEff_70"],
#    ["MV2r",      "HybBEff_70"],
#    ["MV2rmu",    "HybBEff_70"],
#    ["DL1r",      "HybBEff_70"],
#    ["DL1rmu",    "HybBEff_70"],
#77%
    ["MV2c10",    "FixedCutBEff_77"],
#    ["MV2c10mu",  "FixedCutBEff_77"],
#    ["MV2c10rnn", "FixedCutBEff_77"],
    ["DL1",       "FixedCutBEff_77"],
#    ["DL1mu",     "FixedCutBEff_77"],
#    ["DL1rnn",    "FixedCutBEff_77"],
#    ["MV2r",      "FixedCutBEff_77"],
#    ["MV2rmu",    "FixedCutBEff_77"],
#    ["DL1r",      "FixedCutBEff_77"],
#    ["DL1rmu",    "FixedCutBEff_77"],
#    ["MV2c10",    "HybBEff_77"],
#    ["MV2c10mu",  "HybBEff_77"],
#    ["MV2c10rnn", "HybBEff_77"],
#   ["DL1",       "HybBEff_77"],
#    ["DL1mu",     "HybBEff_77"],
#    ["DL1rnn",    "HybBEff_77"],
#    ["MV2r",      "HybBEff_77"],
#    ["MV2rmu",    "HybBEff_77"],
#    ["DL1r",      "HybBEff_77"],
#    ["DL1rmu",    "HybBEff_77"],
#85%
    ["MV2c10",    "FixedCutBEff_85"],
#    ["MV2c10mu",  "FixedCutBEff_85"],
#    ["MV2c10rnn", "FixedCutBEff_85"],
    ["DL1",       "FixedCutBEff_85"],
#    ["DL1mu",     "FixedCutBEff_85"],
#    ["DL1rnn",    "FixedCutBEff_85"],
#    ["MV2r",      "FixedCutBEff_85"],
#    ["MV2rmu",    "FixedCutBEff_85"],
#    ["DL1r",      "FixedCutBEff_85"],
#    ["DL1rmu",    "FixedCutBEff_85"],
#    ["MV2c10",    "HybBEff_85"],
#    ["MV2c10mu",  "HybBEff_85"],
#    ["MV2c10rnn", "HybBEff_85"],
#    ["DL1",       "HybBEff_85"],
#    ["DL1mu",     "HybBEff_85"],
#    ["DL1rnn",    "HybBEff_85"],
#    ["MV2r",      "HybBEff_85"],
#    ["MV2rmu",    "HybBEff_85"],
#    ["DL1r",      "HybBEff_85"],
#    ["DL1rmu",    "HybBEff_85"],
#DL1 c-tagger
#    ["DL1rnn", "CTag_Tight"],
#    ["DL1rnn", "CTag_Loose"],
#    ["DL1", "CTag_Tight"],
#    ["DL1", "CTag_Loose"],
#MV2 c-tagger
#    ["MV2cl100_MV2c100", "CTag_Tight"],
#    ["MV2cl100_MV2c100", "CTag_Loose"],
# 30% for efficiency maps, requested by Matthias, implemented by Jonathan in Efficiency Maps
#    ["MV2c10",    "FixedCutBEff_30"],
    ]

#
# We are only looking at the following (a nice way to add a function onto an object!):
#

sfObject.restrict_good = lambda self: self.filter(
    taggers=taggers,
    jets=["AntiKt4EMTopoJets","AntiKtVR30Rmax4Rmin02TrackJets"]
    ).verify_OPs("21")

sfObject.restrict_ignore = lambda self: self.filter(
    ignore=[".*25-pt-30.*"]
    )

sfObject.restrict_ignore_tight = lambda self: self.filter(
    ignore=[".*25-pt-30.*",".*200-pt-300.*",".*250-pt-300.*",".*300-pt-400.*"]
    )


sfObject.restrict = lambda self: self.restrict_good().restrict_ignore()

sfObject.restrict_tight = lambda self: self.restrict_good().restrict_ignore_tight()


####################################
# b-jets

# recommendations from release 21
#ttbar_pdf_7_sf = files("bjets/ttbar_pdf/btag*.txt") \
#                 .restrict() \
#                 .filter(analyses = ["ttbar_PDF"])

test_bjets = files("test_bjets/btag*.txt")
    

####################################
# all together for calo-jets
all_calojets = test_bjets
 
####################################
# The CDI file.

master_cdi_file = all_calojets
defaultSFs = master_cdi_file.make_cdi("test-CDI", "defaults.txt","cdi_eff_maps_Oct_2018.root","BTag_WP_Sep_2018.root","Continuous-CDI-02Oct2018.root","21")
master_cdi_file.plot("MC16-CDI", effOnly=True)
#master_cdi_file.dump(linage=True, name="master-cdi-linage")
#master_cdi_file.plot("MC16-CDI-Tagger-Trends", effOnly=True, byTaggerEff=True)
#master_cdi_file.dump(sysErrors = True, name="master")
#master_cdi_file.dump(metadata = True, name="master-metadata")
#(sources_bjets+sources_cjets+sources_ljets).dump(sysErrors = True, name="sources")

master_cdi_file.make_smooth("MC16-CDI","1","0.74","300")
#master_cdi_file.make_nuisance_parameters("MC16-CDI")

# Done!
