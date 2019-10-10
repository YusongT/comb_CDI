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

title = "Recommendations of flavor tagging results for release 21"
name = "2017-21-13TeV"
description = "Flavor tagging recommendations for release 21"

#
# Legal taggers. These will be used lower down to filter out the inputs to make sure
# we are dealing only with what we want to deal with.
#

#taggers =  [[tagger_i,wp_i] for wp_i in ['FixedCutBEff_'+x for x in ['60','70','77','85']] for tagger_i in ['MV2c10','MV2r','MV2rmu','DL1','DL1r','DL1rmu']]

taggers = [[tagger_i,wp_i] for wp_i in ['FixedCutBEff_'+x for x in ['60','70','77','85']] for tagger_i in ['MV2c10']]

#taggers+= [
#DL1 c-tagger
#    ["DL1rnn", "CTag_Tight"],
#    ["DL1rnn", "CTag_Loose"],
#    ["DL1", "CTag_Tight"],
#    ["DL1", "CTag_Loose"],
# 30% for efficiency maps, requested by Matthias, implemented by Jonathan in Efficiency Maps
#    ["MV2c10",    "FixedCutBEff_30"],
#    ]

#
# We are only looking at the following (a nice way to add a function onto an object!):
#

sfObject.restrict_good = lambda self: self.filter(
    taggers=taggers,
    #jets=["AntiKt4EMTopoJets","AntiKt2PV0TrackJets","AntiKtVR30Rmax4Rmin02TrackJets","AntiKt4EMPFlowJets"],
    jets=["AntiKt4EMPFlowJets"],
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
ttbar_pdf_7_sf = files("bjets/ttbar_pdf/btag*.txt") \
                 .restrict() \
                 .filter(analyses = ["ttbar_PDF"])

# extrapolation
#mcCalib_b = files("extrap/bjets/MCcalibCDI*.txt") \
#            .restrict()

#ttbar_pdf_extrap = (mcCalib_b + ttbar_pdf_7_sf) \
#                    .extrapolate("Run2MCcalib")

sources_bjets = ttbar_pdf_7_sf


####################################
# c-jets

# recommendations from release 21
#ttc_sf = files("cjets/ttbarC/ttbarC*2016*.txt") + files("cjets/ttbarC/ttbarC*Hyb*") \
ttc_sf = files("cjets/ttbarC/ttbarC*.txt")  \
         .restrict() \
         .filter(analyses = ['ttbarC'])


# extrapolation to high pT
#mcCalib_c = files("extrap/cjets/ttC_MCcalibCDI_ttbar_c*") + files("extrap/tjets/ttC_MCcalibCDI_ttbar_t*") \
#            .restrict()

#ttc_sf_extrap = (mcCalib_c + ttc_sf) \
#                    .extrapolate("Run2MCcalib_ttC")

sources_cjets = ttc_sf

####################################
# tau-jets

# extrapolation to tau-jets
#ttc_tau_sf = ttc_sf.add_sys("extrapolation from charm", "22%", changeToFlavor="tau")

# extrapolation to high pT
#ttc_tau_sf_extrap = (mcCalib_c + ttc_tau_sf) \
#                    .extrapolate("Run2MCcalib_ttC")

####################################
# light-jets


# recommendations from release 21

negative_tag_Zjet = files("ljets/negative_tags/NegTagZjets*.txt") \
                    .restrict() \
                    .filter(analyses = ["negative_tag_Zjet"])

# extrapolation to high pT
#mcCalib_l = files("extrap/ljets/MCcalibCDI_ttbar_l*") \
#            .restrict()

#negative_tag_Zjet_sf = (mcCalib_l + negative_tag_Zjet) \
#                       .extrapolate("Run2MCcalib")

negative_tags_sf = files("ljets/negative_tags/negtag*.txt") \
                       .restrict() \
                       .filter(analyses = ["negative_tags"])

#sources_ljets = negative_tag_Zjet_sf + negative_tags_sf
sources_ljets = negative_tag_Zjet + negative_tags_sf

###### c-tagger ##########

#cTag_ttbar_pdf_7_all = (files("ctagger/bjets/ttbar_pdf/*emu*7bins*.txt") \
#                   + files("ctagger/bjets/ttbar_pdf/*ll*7bins*.txt")) \
#                  .restrict() \
#                  .filter(analyses = ["PDF_6bins_emu_2j", "PDF_6bins_emu_3j", \
#                                      "PDF_6bins_ll_2j",  "PDF_6bins_ll_3j"])

#cTag_ttbar_pdf_7_2j = cTag_ttbar_pdf_7_all \
#                 .filter(analyses = ["PDF_6bins_emu_2j", "PDF_6bins_ll_2j"])

#cTag_ttbar_pdf_7_3j = cTag_ttbar_pdf_7_all \
#                 .filter(analyses = ["PDF_6bins_emu_3j", "PDF_6bins_ll_3j"])

#cTag_ttbar_pdf_7_combined_withchi2 = (cTag_ttbar_pdf_7_all).bbb_fit("cTag_ttbar_pdf_7b", saveCHI2Fits=True)
#cTag_ttbar_pdf_7_combined = cTag_ttbar_pdf_7_combined_withchi2.filter(analyses=["cTag_ttbar_pdf_7b"])

#cTag_ttbar_pdf_fits = cTag_ttbar_pdf_7_combined

#cTag_mcCalib_b_all = files("ctagger/extrapolate/MCcalibCDI*Zprimebb5000_b*.txt") \
#                .restrict()

#cTag_ttbar_extrapolated = (cTag_mcCalib_b_all \
#                      + cTag_ttbar_pdf_fits ) \
#                      .extrapolate("Run2MCcalib")

### light jets
#cTag_mcbased_sf = files("ctagger/lightjets/MCBased*.txt") \
#             .restrict()
#cTag_NegTagZjets_DL1 = files("ctagger/lightjets/NegTagZjets_AntiKt4EMTopoJets_DL1*") \
#             .restrict()


# charm jets

#cTag_ttc_sf = files("ctagger/cjets/ttbarC/*.txt") \
#              .restrict()

#cTag_tau_ttc_sf = cTag_ttc_sf.add_sys("extrapolation from charm", "22%", changeToFlavor="tau")


#cTag_mcCalib_ttc = files("ctagger/extrapolate/ttC_MCcalibCDI*ttbar_c*") + files("ctagger/extrapolate/ttC_MCcalibCDI*ttbar_t*") \
#              .restrict()

#cTag_ttc_sf_extrapolated = (cTag_mcCalib_ttc + cTag_ttc_sf) \
#                       .extrapolate("Run2MCcalib_ttC")

#cTag_tau_ttc_sf_extrapolated = (cTag_mcCalib_ttc + cTag_tau_ttc_sf) \
#                           .extrapolate("Run2MCcalib_ttC")

#all_cTag_calojets =  cTag_ttbar_extrapolated + cTag_mcbased_sf + cTag_ttc_sf_extrapolated + cTag_tau_ttc_sf_extrapolated + cTag_NegTagZjets_DL1

####################################
# all together for calo-jets
#all_calojets = ttbar_pdf_extrap \
#               + ttc_sf_extrap \
#               + ttc_tau_sf_extrap \
#               + negative_tag_Zjet_sf + negative_tags_sf + all_cTag_calojets

all_calojets = sources_bjets \
    + sources_cjets \
    + sources_ljets

####################################
# The CDI file.

master_cdi_file = all_calojets
defaultSFs = master_cdi_file.make_cdi("MC16-CDI", "defaults.txt","cdi_eff_maps_June2019.root","BTag_WP_April2019.root","Continuous-CDI-29Jul2019.root","21")
#master_cdi_file.plot("MC16-CDI", effOnly=True)
#master_cdi_file.dump(linage=True, name="master-cdi-linage")
#master_cdi_file.plot("MC16-CDI-Tagger-Trends", effOnly=True, byTaggerEff=True)
#master_cdi_file.dump(sysErrors = True, name="master")
#master_cdi_file.dump(metadata = True, name="master-metadata")
#(sources_bjets+sources_cjets+sources_ljets).dump(sysErrors = True, name="sources")
#master_cdi_file.make_smooth("MC16-CDI","1","0.5","300")
#master_cdi_file.make_smooth("MC16-CDI","1","0.4","0.2","6.7","300")
#master_cdi_file.make_nuisance_parameters("MC16-CDI")

# Done!
