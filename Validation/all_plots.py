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



ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasLabels.C')

ROOT.SetAtlasStyle()

taggers = ['MV2c10', 'DL1']

jet_collections = []
jet_collections.append("AntiKt4EMTopoJets")
jet_collections.append("AntiKt4EMPFlowJets")
jet_collections.append("AntiKtVR30Rmax4Rmin02TrackJets")

wpoints = []
wpoints.append("FixedCutBEff_60")
wpoints.append("FixedCutBEff_70")
wpoints.append("FixedCutBEff_77")
wpoints.append("FixedCutBEff_85")

flavours = []
flavours.append("B")
flavours.append("C")
flavours.append("T")
flavours.append("Light")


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

    for tagger in taggers:
        for jet in jet_collections:
            for wp in wpoints:
                for flavour in flavours:
                    path = tagger + '/' + jet + '/' + wp + '/' + flavour + '/'
                    
                    c = ROOT.TCanvas()

                    #Get TH2 objects from smoothed CDI file
                    f = ROOT.TFile('../CalibrationResults/2017-21-13TeV-MC16-CDI_smooth.root', 'READ')
                    container = f.GetKeyObject(path, 'default_SF')
                    sf = container['result'] # Contains the SF TH2 binned in pt - eta (need to project it one 1D to get SFs plots in 0 < abs(eta) < 2.5)
                    tot_sys = container['systematics'] # Contains total systematic uncertainty - TH2 binned in pt - eta
                    extrap = container['extrapolation'] # Contains few bins of the extrapolation 
                    
                    #Get TH2 objects from unsmoothed CDI (data)
                    g = ROOT.TFile('../CalibrationResults/2017-21-13TeV-MC16-CDI.root', 'READ')
                    container_1 = g.GetKeyObject(path, 'default_SF')
                    sf_1 = container_1['result']
                    tot_sys_1 = container_1['systematics']
                    #extrap_1 = container_1['extrapolation']
                    
                    #Get all smoothed histograms (central, sys_up, sys_down)
                    h = sf.ProjectionY('smoothed')
                    h_sys = tot_sys.ProjectionY('systematics')
                    h_sys_up = h.Clone('h_sys_up')
                    h_sys_down = h.Clone('h_sys_down')
                    h_sys_up.Add(h_sys)
                    h_sys_down.Add(h_sys,-1)
                    
                    #Get all unsmoothed histograms (data) (central point, sys_up, sys_down)
                    h_1 = sf_1.ProjectionY('unsmoothed')
                    h_sys_1 = tot_sys_1.ProjectionY('systematics_1')
                  
                    for i in xrange(1,h_1.GetNbinsX()+1):
                        stat_error = h_1.GetBinError(i)
                        tot_error = ROOT.TMath.Sqrt(stat_error **2 + h_sys_1.GetBinContent(i)**2)
                        h_1.SetBinError(i, tot_error)
                    
                    #Plotting options
                    maxi = 1.2* h_sys_up.GetMaximum()
                    mini = 0.95 * h_sys_down.GetMinimum()
                    
                    h.GetYaxis().SetRangeUser(mini,maxi)
                    h.GetYaxis().SetTitle('b-tagging efficiency SF')
                    h.GetXaxis().SetTitle("jet p_{T} [GeV]")
                    h.SetLineColor(ROOT.kGreen+3)
                    h.SetLineWidth(2)
                    h.GetXaxis().SetTitleSize(0.05)
                    h.GetXaxis().SetTitleOffset(1.35)
                    h.GetXaxis().SetLabelSize(0.05)
                    h.GetXaxis().SetLabelOffset(0.01)
                    h.GetYaxis().SetLabelSize(0.05)
#                    h.GetYaxis().SetLabelOffset(0.001)
                    h.GetYaxis().SetTitleOffset(1.35)
                    h.GetYaxis().SetTitleSize(0.05)
                    h.Draw()

                    h_sys_up.SetLineColor(ROOT.kBlack)
                    h_sys_up.SetFillColor(ROOT.kGreen+2)
                    h_sys_up.SetFillStyle(3001)
                    h_sys_down.SetLineColor(ROOT.kBlack)
                    h_sys_down.SetFillColorAlpha(0,1)
                    h_sys_down.SetFillStyle(3001)
                    
                    h_sys_up.Draw('same')
                    h_sys_down.Draw('same')
                    
                    h_1.SetMarkerStyle(ROOT.kFullCircle)
                    h_1.SetLineColor(ROOT.kBlack)
                    h_1.SetMarkerColor(ROOT.kBlack)
                    h_1.Draw("E same")

                    
                    leg = ROOT.TLegend(0.7,0.7,0.9,0.9)
                    leg.AddEntry(h_sys_up,"Smoothed SF","f")
                    leg.AddEntry(h_1,"Unsmoothed SF","LEP")
                    leg.SetBorderSize(1)
                    leg.SetFillColor(0)
                    leg.SetLineWidth(0)
                    leg.SetTextSize(0.042)
                    leg.Draw()
                 
                    ROOT.ATLASLabel(0.2,0.88,"Internal")
                    ROOT.myText(0.2,0.82,1,"#sqrt{s}= 13 TeV, 36 fb^{-1}")
                    ROOT.myText(0.2,0.76,1,'%s, %s-jets, %s'%(tagger,flavour.lower(),wp.replace('FixedCutBEff_',''))+'%' + ' Single Cut OP' )
                    ROOT.myText(0.2,0.70,1,jet)

                    ROOT.gPad.RedrawAxis()

                    print_path = 'output/plots/%s/'%tagger
                    if not os.path.isdir(print_path):
                        os.makedirs(print_path)
                    c.Print( print_path + jet + '_' + wp + '_' + flavour + '.png')
                    
