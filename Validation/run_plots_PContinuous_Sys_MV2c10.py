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
h_total = TH1F("h_total", "", 9, array('d',binLowE))
h_indv = TH1F("h_indv", "", 9, array('d',binLowE))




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
                
                c_total = ROOT.TCanvas("canvas_total","",1200,900)
                c_indv  = ROOT.TCanvas("canvas_indv","",1200,900)

                #Get TH2 objects from smoothed CDI file
                f = ROOT.TFile('../CalibrationResults/2020-21-13TeV-MC16-CDI-2020-03-11_v3.root', 'READ')
                container = f.GetKeyObject(path, 'default_SF')
                sf = container['result'] # Contains the SF TH2 binned in pt - eta (need to project it one 1D to get SFs plots in 0 < abs(eta) < 2.5)
                tot_sys = container['systematics'] # Contains total systematic uncertainty - TH2 binned in pt - eta
                tot_sys_indv = container['FT_EFF_MC_stat_nominal'] 




                for k in range(1, tot_sys.GetZaxis().GetNbins()+1):
                    for i in range(1, tot_sys.GetXaxis().GetNbins()+1):

                        tot_sys_value = tot_sys.GetBinContent(i,1,k)
                        tot_sys_indv_value = tot_sys_indv.GetBinContent(i,1,k)
                        h_total.SetBinContent(i,tot_sys_value)    
                        h_indv.SetBinContent(i,tot_sys_indv_value)    
                        
#------------------------------------------------------------------------
#Sys_total_plotting:
                    c_total.cd()
                    h_total.Draw('Hist')
                        
#set Y-axis limit:
                        
                    maxi = 1.3* h_total.GetMaximum()
                    mini = 0
                    h_total.GetYaxis().SetRangeUser(mini,maxi)
                    
#title and axis names:
                    
                    h_total.GetXaxis().SetTitle("jet p_{T} [GeV]")
                    h_total.GetYaxis().SetTitle("b-tagging efficiency SF")
                    
#add ATLAS Legend:
                    
                    leg = ROOT.TLegend(0.8,0.8,0.9,0.9)
                    ROOT.ATLASLabel(0.2,0.9,"Internal", 1)
                    ROOT.myText(0.2,0.85,1,"#sqrt{s}= 13 TeV, 140 fb^{-1}")
                    ROOT.myText(0.2,0.80,1,'MV2c10, ' + 'total'  + wp + ', b-jets')
                    ROOT.myText(0.2,0.75,1,jet)
                    
#save & display:
                    
                    c_total.SaveAs( "MV2c10_sys_total"+ '_'  + jet + '_' +"TagBin_" + str(k)+ '_' + wp + '_' + flavour + '.pdf')
                    
#------------------------------------------------------------------------
#Sys_indv_Plotting:
                    
                    c_indv.cd()
                    h_indv.Draw('Hist')
#set Y-axis limit:
                    
                    maxi = 1.3* h_indv.GetMaximum()
                    mini = 0
                    h_indv.GetYaxis().SetRangeUser(mini,maxi)
                    
#title and axis names:
                    
                    h_indv.GetXaxis().SetTitle("jet p_{T} [GeV]")
                    h_indv.GetYaxis().SetTitle("b-tagging efficiency SF")
                    
#add ATLAS Legend:
                    
                    leg = ROOT.TLegend(0.8,0.8,0.9,0.9)
                    ROOT.ATLASLabel(0.2,0.9,"Internal", 1)
                    ROOT.myText(0.2,0.85,1,"#sqrt{s}= 13 TeV, 140 fb^{-1}")
                    ROOT.myText(0.2,0.80,1,'MV2c10, ' + 'indv' +  wp + ', b-jets')
                    ROOT.myText(0.2,0.75,1,jet)
                    
#save & display:
                    
                    c_indv.SaveAs( "MV2c10_sys_indv"+ '_'  + jet + '_' + "TagBin_" + str(k)+ '_' + wp + '_' + flavour + '.pdf')                       

#------------------------------------------------------------------------
                        
