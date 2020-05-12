#Script to plot scale factors as a function of pT from the CDI file
#author: Santu Mondal(santu.mondal@cern.ch)


import math
import os, sys
import ROOT
import collections
from ROOT.Analysis import CalibrationDataHistogramContainer

from ROOT import TH1F,TGraph
from array import array

ROOT.gROOT.ProcessLine('.L AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L AtlasLabels.C')
ROOT.gROOT.ProcessLine('.L AtlasUtils.C')

ROOT.SetAtlasStyle()

jet_collections = []
#jet_collections.append("AntiKt4EMPFlowJets_BTagging201903")
jet_collections.append("AntiKt4EMPFlowJets_BTagging201810")

wpoints = []
wpoints.append("Continuous")

flavours = []
flavours.append("B")

#h = TH1F("h", " ", 9, 0, 350)

binLowE = [20,30,40,60,85,110,140,175,250,400]
h_stat= TH1F("h_stat", "", 9, array('d',binLowE))
h_sys=TH1F("h_sys", "", 9, array('d',binLowE))
h_total=TH1F("h_total", "", 9, array('d',binLowE))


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


    for jet in jet_collections:
        for wp in wpoints:
            for flavour in flavours:
                path = 'MV2c10/' + jet + '/' + wp + '/' + flavour + '/'
                
                c_stat = ROOT.TCanvas("canvas_stat","",1200,900)
                c_sys = ROOT.TCanvas("canvas_sys","",1200,900)
                c_total = ROOT.TCanvas("canvas_total","",1200,900)

                #Get TH2 objects from smoothed CDI file
                f = ROOT.TFile('../CalibrationResults/2020-21-13TeV-MC16-CDI-2020-03-11_v3.root', 'READ')
                container = f.GetKeyObject(path, 'default_SF')
                sf = container['result'] # Contains the SF TH2 binned in pt - eta (need to project it one 1D to get SFs plots in 0 < abs(eta) < 2.5)
                tot_sys = container['systematics'] # Contains total systematic uncertainty - TH2 binned in pt - eta

#------------------------------------------------------------------------

                for k in range(1,6):
                    for i in range(1, sf.GetXaxis().GetNbins()+1):
                        sf_value = sf.GetBinContent(i,1,k)
                        sf_error_stat = sf.GetBinError(i,1,k)
                        sf_error_sys = tot_sys.GetBinContent(i,1,k)
                        
                        h_stat.SetBinContent(i,sf_value)
                        h_stat.SetBinError(i,sf_error_stat)                            
                        
                        
                        h_sys.SetBinContent(i,sf_value)
                        h_sys.SetBinContent(i,sf_error_sys)
                        
                        h_total.SetBinContent(i,sf_value)
                        sf_total = math.sqrt(sf_error_stat**2 + sf_error_sys**2)
                        h_total.SetBinError(i,sf_total)    

#Stat:
#---------------------------------------------------------------------------

                    c_stat.cd()
                    h_stat.Draw('Histe')

                    maxi_stat = 1.3* h_stat.GetMaximum()
                    mini_stat = 0.9* h_stat.GetMinimum()

                    h_stat.GetYaxis().SetRangeUser(mini_stat,maxi_stat)
                    h_stat.GetXaxis().SetTitle("jet p_{T} [GeV]")
                    h_stat.GetYaxis().SetTitle("b-tagging efficiency SF_Stat")


                    leg = ROOT.TLegend(0.8,0.8,0.9,0.9)
                    ROOT.ATLASLabel(0.2,0.9,"Internal", 1)
                    ROOT.myText(0.2,0.85,1,"#sqrt{s}= 13 TeV, 140 fb^{-1}")
                    ROOT.myText(0.2,0.80,1,'MV2c10, ' + wp + ', b-jets')
                    ROOT.myText(0.2,0.75,1,jet)


                    c_stat.SaveAs( "output_stat"+ '_' + jet + '_' + "TagBin_" + str(k)+ '_' + wp + '_' + flavour + '.pdf')
#                    raw_input("press enter to continue")

#Sys:
#---------------------------------------------------------------------------

                    c_sys.cd()
                    h_sys.Draw('Histe')
  
#                    maxi_sys = 1.3* h_sys.GetMaximum()
#                    mini_sys = 0.9* h_sys.GetMinimum()
                    
#                    h_sys.GetYaxis().SetRangeUser(mini_sys,maxi_sys)
                    h_sys.GetXaxis().SetTitle("jet p_{T} [GeV]")
                    h_sys.GetYaxis().SetTitle("b-tagging efficiency SF_Sys")
                    
                    leg = ROOT.TLegend(0.8,0.8,0.9,0.9)
                    ROOT.ATLASLabel(0.2,0.9,"Internal", 1)
                    ROOT.myText(0.2,0.85,1,"#sqrt{s}= 13 TeV, 140 fb^{-1}")
                    ROOT.myText(0.2,0.80,1,'MV2c10, ' + wp + ', b-jets')
                    ROOT.myText(0.2,0.75,1,jet)
                    
                    c_sys.SaveAs( "output_sys"+ '_'  + jet + '_' + "TagBin_" + str(k)+ '_' + wp + '_' + flavour + '.pdf')
#                    raw_input("press enter to continue")

#Total:
#---------------------------------------------------------------------------

                    c_total.cd()
                    h_total.Draw('Histe')

                    maxi_total = 1.3* h_total.GetMaximum()
                    mini_total = 0.9* h_total.GetMinimum()
                    
                    h_total.GetYaxis().SetRangeUser(mini_total,maxi_total)
                    h_total.GetXaxis().SetTitle("jet p_{T} [GeV]")
                    h_total.GetYaxis().SetTitle("b-tagging efficiency SF_total")
                    
                    leg = ROOT.TLegend(0.8,0.8,0.9,0.9)
                    ROOT.ATLASLabel(0.2,0.9,"Internal", 1)
                    ROOT.myText(0.2,0.85,1,"#sqrt{s}= 13 TeV, 140 fb^{-1}")
                    ROOT.myText(0.2,0.80,1,'MV2c10, ' + wp + ', b-jets')
                    ROOT.myText(0.2,0.75,1,jet)
                    
                    c_total.SaveAs( "output_total"+ '_'  + jet + '_' + "TagBin_" + str(k)+ '_' + wp + '_' + flavour + '.pdf')
#                    raw_input("press enter to continue")

