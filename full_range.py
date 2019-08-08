#Script to plot histograms of smoothed/unsmoothed data from the CDI file 
#author: hayden.alexander.smith@cern.ch

import os, sys
import ROOT
import collections
import numpy as np
from matplotlib import pyplot as plt
from matplotlib import rc
from ROOT.Analysis import CalibrationDataHistogramContainer

#ROOT.gROOT.ProcessLine('.L /home/haydensmith/atlas_style/AtlasStyle.C')
#ROOT.gROOT.ProcessLine('.L /home/haydensmith/atlas_style/AtlasLabels.C')
#ROOT.gROOT.ProcessLine('.L /home/haydensmith/atlas_style/AtlasUtils.C')

#ROOT.SetAtlasStyle()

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

tagger = 'MV2c10'
flavour = 'B'
jet = 'AntiKt4EMTopoJets'
wp = 'FixedCutBEff_70'

if __name__ == '__main__':

    d = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_smooth_full_range.root','READ')
    container_0 = d.GetKeyObject('MV2c10/AntiKt4EMTopoJets/FixedCutBEff_70/B/','default_SF')
    sf_0 = container_0['result']
    tot_sys_0 = container_0['systematics']

    h_0 = sf_0.ProjectionY('smoothed_full')
    h_sys_0 = tot_sys_0.ProjectionY('h_sys_0')
    h_sys_up_0 = h_0.Clone('h_sys_up_0')
    h_sys_down_0 = h_0.Clone('h_sys_down_0')
    h_sys_up_0.Add(h_sys_0)
    h_sys_down_0.Add(h_sys_0,-1)

    g = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_full_range.root', 'READ')
    container_1 = g.GetKeyObject('MV2c10/AntiKt4EMTopoJets/FixedCutBEff_70/B/', 'default_SF')
    sf_1 = container_1['result']
    tot_sys_1 = container_1['systematics']
    extrap_1 = container_1['extrapolation']

    h_1 = sf_1.ProjectionY('unsmoothed')
    h_sys_1 = tot_sys_1.ProjectionY('systematics_1')

    for i in xrange(1,h_1.GetNbinsX() + 1): #skip underflow bin                                                                                                                                                                                                                
        stat_error = h_1.GetBinError(i)
        tot_error = ROOT.TMath.Sqrt(stat_error **2 + h_sys_1.GetBinContent(i)**2)
        h_1.SetBinError(i, tot_error)


    X_smooth_full, Y_smooth_full, Y_smooth_up_full, Y_smooth_down_full = [], [], [], []

    for i in range(1,h_0.GetNbinsX()+1):
        X_smooth_full.append(h_0.GetBinCenter(i))
        Y_smooth_full.append(h_0.GetBinContent(i))
        Y_smooth_up_full.append(h_sys_up_0.GetBinContent(i))
        Y_smooth_down_full.append(h_sys_down_0.GetBinContent(i))


    X, Y, Y_err = [], [], []

    for i in range(1,h_1.GetNbinsX()+1):
        X.append(h_1.GetBinCenter(i))
        Y.append(h_1.GetBinContent(i))
        Y_err.append(h_1.GetBinError(i))

    maxi = 1.2*h_sys_up_0.GetMaximum()
    mini = 0.95 *h_sys_down_0.GetMinimum()
    
    #rc('text', usetex=True)
    textstr = '\n'.join((
            r'$\mathbf{ATLAS}$ Work in Progress',
            r'$\sqrt{s}= 13\ \mathrm{TeV}, 80.5\ \mathrm{fb}^{-1}$',
            '%s, %s-jets, %s'%(tagger,flavour.lower(),wp.replace('FixedCutBEff_',''))+'%' + ' Single Cut OP',
            jet))    
    
    plt.rcParams["font.family"] = "sans-serif"
    plt.figure(figsize=(8.33333,6.25))
    plt.plot(X_smooth_full,Y_smooth_full,color='#FFCCAC',label='Smoothed SF',alpha=1.0)
    plt.plot(X_smooth_full,Y_smooth_up_full,'g',linewidth=0,alpha=0.3)
    plt.plot(X_smooth_full,Y_smooth_down_full,'g',linewidth=0,alpha=0.3)
    plt.errorbar(X, Y, [Y_err,Y_err], fmt='.k',markersize=10, label='Data')
    plt.text(22,maxi-0.01, textstr, fontsize = 16, verticalalignment='top',linespacing=2)

    plt.fill_between(np.array(X_smooth_full).ravel(),Y_smooth_down_full,Y_smooth_up_full,facecolor='#FFCCAC',alpha=0.4)
    plt.xlabel('Jet $p_T$ [GeV]',fontsize=22, horizontalalignment='right', x=1.0)
    plt.ylabel('$b$-jet tagging scale factor',fontsize=22,horizontalalignment='right', y=1.0)
    plt.xticks(fontsize=22)
    plt.yticks(fontsize=22)
    plt.legend(loc='upper right',fontsize=16,frameon=False)


    plt.ylim(mini,maxi)
    plt.xscale('log')
    
    if jet == 'AntiKt4EMTopoJets':
        if flavour == 'B':
            plt.xlim(20,600)
        if flavour == 'C':
            plt.xlim(20,250)
        if flavour == 'Light':
            plt.xlim(20,300)
    if jet == 'AntiKtVR30Rmax4Rmin02TrackJets':
        if flavour == 'B':
            plt.xlim(20,250)
        if flavour == 'C':
            plt.xlim(20,140)
        if flavour == 'Light':
            plt.xlim(20,300)
                                    
    plt.tight_layout()
    #plt.show()                                          
    plt.savefig('full_range.png')
    
