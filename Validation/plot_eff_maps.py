#Script to plot histograms of smoothed/unsmoothed data from the CDI file 
#author: hayden.alexander.smith@cern.ch marko.stamenkovic@cern.ch

import os, sys
import ROOT
import collections
import argparse

ROOT.xAOD.Init().ignore()
from ROOT.Analysis import CalibrationDataHistogramContainer

parser = argparse.ArgumentParser()
parser.add_argument('--batch', action = 'store_true')
args = parser.parse_args()

if args.batch:
    ROOT.gROOT.SetBatch(ROOT.kTRUE)

#eos_plots = '/eos/user/m/mstamenk/CDI-VHcc-plots/'
eos_plots = 'output/MCMC/'
if not os.path.exists(eos_plots):
    os.makedirs(eos_plots)


ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasLabels.C')

ROOT.SetAtlasStyle()

#taggers = ['DL1','DL1r','DL1rmu']
taggers = ['DL1','MV2c10']

jet_collections = []
#jet_collections.append("AntiKt4EMPFlowJets_BTagging201903")
#jet_collections.append("AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903")
jet_collections.append("AntiKtVR30Rmax4Rmin02TrackJets_BTagging201810")
jet_collections.append("AntiKt4EMPFlowJets_BTagging201810")
jet_collections.append("AntiKt4EMTopoJets_BTagging201810")

wpoints = []
#wpoints.append("CTag_Tight_Veto_MV2c10_FixedCutBEff_70")
#wpoints.append("CTag_Tight")
wpoints.append("FixedCutBEff_60")
wpoints.append("FixedCutBEff_70")
wpoints.append("FixedCutBEff_77")
wpoints.append("FixedCutBEff_85")

flavours = []
flavours.append("B")
flavours.append("C")
flavours.append("T")
flavours.append("Light")

#DSIDs = ['410250','410470','411233','410558','410464','default']
DSIDs = ['410250','410470','410558','default']
MAPS = ['_Eff','_CalibrationBinned_Eff']
#MAPS = ['_CalibrationBinned_Eff']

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



if __name__ == '__main__':

    f = ROOT.TFile('../CalibrationResults/2020-21-13TeV-MC16-CDI_smooth.root', 'READ')
#    f = ROOT.TFile('../../2017-21-13TeV-MC16-CDI-July10_2019.root', 'READ')
#    f = ROOT.TFile('../../2017-21-13TeV-MC16-CDI-May_04_2019.root', 'READ')
#    f = ROOT.TFile('/afs/cern.ch/work/g/gkoren/public/CDI_Files/2017-21-13TeV-MC16-CDI-July10_2019_temp.root','READ')
    for tagger in taggers:
        for jet_collection in jet_collections:
            for wp in wpoints:
                for flavour in flavours:
                    for dsid in DSIDs:
                        for maps in MAPS:
                            path = '%s/%s/%s/%s'%(tagger,jet_collection,wp,flavour)
                            obj = '%s%s'%(dsid,maps)
                            print path + '/' + obj
                            result = f.GetKeyObject(path,obj)['result']
                            c = ROOT.TCanvas()
                            result.Draw('colz')
                            c.SetRightMargin(0.2)
                            c.Print(eos_plots +'/' +path.replace('/','_') + '_' + obj + '.png')

    for tagger in taggers:
        for jet_collection in jet_collections:
            for wp in wpoints:
                for flavour in flavours:
                    for dsid in DSIDs:
                        mcmc = 'default'
                        if dsid != mcmc:
                            path = '%s/%s/%s/%s'%(tagger,jet_collection,wp,flavour)
                            obj = '%s%s'%(dsid,'_CalibrationBinned_Eff')
                            obj2 = '%s%s'%(mcmc,'_CalibrationBinned_Eff')
                            print path + '/' + obj
                            result = f.GetKeyObject(path,obj)['result']
                            mcmc_result = f.GetKeyObject(path,obj2)['result']
                            mcmc_result.Divide(result)
                            c = ROOT.TCanvas()
                            c.SetRightMargin(0.2)
                            mcmc_result.Draw('colz')
                            c.Print(eos_plots + '/' + path.replace('/','_') + '_' + mcmc + '_' + obj + '.png')

                   
