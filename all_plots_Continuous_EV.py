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
jet_collections.append("AntiKt4EMPFlowJets")

wpoints = []
wpoints.append("Continuous")

flavours = []
flavours.append("B")

#h = TH1F("h", " ", 9, 0, 350)

binLowE = [20,30,40,60,85,110,140,175,250,400]
h = TH1F("h", "", 9, array('d',binLowE))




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
                
                c = ROOT.TCanvas("canvas","",1200,900)

                #Get TH2 objects from smoothed CDI file
                f = ROOT.TFile('../CalibrationResults/2017-21-13TeV-MC16-CDI_smooth.root', 'READ')
                container = f.GetKeyObject(path, 'default_SF')
                sf = container['result'] # Contains the SF TH2 binned in pt - eta (need to project it one 1D to get SFs plots in 0 < abs(eta) < 2.5)
                tot_sys = container['systematics'] # Contains total systematic uncertainty - TH2 binned in pt - eta

#                sf.Draw()
#                c1.SaveAs('Output_' + jet + '_' + wp + '_' + flavour + '.png')
#                raw_input("press enter to continue")

#------------------------------------------------------------------------

                print(sf.GetXaxis().GetNbins(),sf.GetYaxis().GetNbins(),sf.GetZaxis().GetNbins()) 
                for j  in range(1, sf.GetYaxis().GetNbins()+1):
                    for k in range(1, sf.GetZaxis().GetNbins()+1):
#                    for k in range(5,6):
                        for i in range(1, sf.GetXaxis().GetNbins()+1):
                            sf_value = sf.GetBinContent(i,j,k)
                            sf_error = sf.GetBinError(i,j,k)
                            sf_error_sys = tot_sys.GetBinContent(i,j,k)
                            print(i,j,k)
                            print(sf_value, sf_error, sf_error_sys)
                            h.SetBinContent(i,sf_value)    
                            sf_tot_unc = math.sqrt(sf_error**2 + sf_error_sys**2)
                            print(sf_tot_unc)
                            h.SetBinError(i,sf_tot_unc)    
                h.Draw('Histe')
#---------------------------------------------------------------------------
#Cosmetics: 

#set Y-axis limit:

                maxi = 1.3* h.GetMaximum()
                mini = 0.9* h.GetMinimum()
                h.GetYaxis().SetRangeUser(mini,maxi)

#title and axis names:

                h.GetXaxis().SetTitle("jet p_{T} [GeV]")
                h.GetYaxis().SetTitle("b-tagging efficiency SF")

#add ATLAS Legend:

                leg = ROOT.TLegend(0.8,0.8,0.9,0.9)
                ROOT.ATLASLabel(0.2,0.9,"Internal", 1)
                ROOT.myText(0.2,0.85,1,"#sqrt{s}= 13 TeV, 80.5 fb^{-1}")
                ROOT.myText(0.2,0.80,1,'MV2c10, ' + wp + ', b-jets')
                ROOT.myText(0.2,0.75,1,jet)

#save & display:

                c.SaveAs( "output" + jet + '_' + wp + '_' + flavour + '.pdf')
                raw_input("press enter to continue")

#-------------------------------------------------------------------------



