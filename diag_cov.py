#Script to plot histograms of smoothed/unsmoothed data from the CDI file 
#author: hayden.alexander.smith@cern.ch

import os, sys
import ROOT
import collections
import numpy as np
from matplotlib import pyplot as plt
from matplotlib import gridspec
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

    d = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_diag_cov_smoothing_0.74.root','READ')
    container_0 = d.GetKeyObject('MV2c10/AntiKt4EMTopoJets/FixedCutBEff_70/B/','default_SF')
    sf_0 = container_0['result']
    tot_sys_0 = container_0['systematics']
    ptav = container_0['pt_average']

    ptaverage = []
    for i in range(0,len(ptav)):
        ptaverage.append(ptav[i])

    h_0 = sf_0.ProjectionY('smoothed_full')
    h_sys_0 = tot_sys_0.ProjectionY('h_sys_0')
    h_sys_up_0 = h_0.Clone('h_sys_up_0')
    h_sys_down_0 = h_0.Clone('h_sys_down_0')
    h_sys_up_0.Add(h_sys_0)
    h_sys_down_0.Add(h_sys_0,-1)

    X_smooth_full, Y_smooth_full, Y_smooth_up_full, Y_smooth_down_full = [], [], [], []

    for i in range(1,h_0.GetNbinsX()+1):
        X_smooth_full.append(h_0.GetBinCenter(i))
        Y_smooth_full.append(h_0.GetBinContent(i))
        Y_smooth_up_full.append(h_sys_up_0.GetBinContent(i))
        Y_smooth_down_full.append(h_sys_down_0.GetBinContent(i))

    f = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_smooth_full_range.root', 'READ')
    container = f.GetKeyObject('MV2c10/AntiKt4EMTopoJets/FixedCutBEff_70/B/', 'default_SF')
    sf = container['result']
    tot_sys = container['systematics']
    extrap = container['extrapolation']


    g = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_full_range.root', 'READ')
    container_1 = g.GetKeyObject('MV2c10/AntiKt4EMTopoJets/FixedCutBEff_70/B/', 'default_SF')
    sf_1 = container_1['result']
    tot_sys_1 = container_1['systematics']
    extrap_1 = container_1['extrapolation']

    h = sf.ProjectionY('smoothed')
    h_sys = tot_sys.ProjectionY('systematics')
    h_sys_up = h.Clone('h_sys_up')
    h_sys_down = h.Clone('h_sys_down')
    h_sys_up.Add(h_sys)
    h_sys_down.Add(h_sys,-1)

    h_1 = sf_1.ProjectionY('unsmoothed')
    h_sys_1 = tot_sys_1.ProjectionY('systematics_1')

    for i in xrange(1,h_1.GetNbinsX() + 1): #skip underflow bin                                                                                                                                                                                                                
        stat_error = h_1.GetBinError(i)
        tot_error = ROOT.TMath.Sqrt(stat_error **2 + h_sys_1.GetBinContent(i)**2)
        h_1.SetBinError(i, tot_error)

    X_smooth, Y_smooth, Y_smooth_up, Y_smooth_down = [], [], [], []
    
    for i in range(1,h.GetNbinsX()+1):
        X_smooth.append(h.GetBinCenter(i))
        Y_smooth.append(h.GetBinContent(i))
        Y_smooth_up.append(h_sys_up.GetBinContent(i))
        Y_smooth_down.append(h_sys_down.GetBinContent(i))

    X, Y, Y_err = [], [], []

    for i in range(1,h_1.GetNbinsX()+1):
        X.append(h_1.GetBinCenter(i))
        Y.append(h_1.GetBinContent(i))
        Y_err.append(h_1.GetBinError(i))

    maxi = 1.2*h_sys_up_0.GetMaximum()
    mini = 0.95 *h_sys_down_0.GetMinimum()

    textstr = '\n'.join((
            'ATLAS Work in Progress',
            r'$\sqrt{s}= 13\ \mathrm{TeV}, 80.5\ \mathrm{fb}^{-1}$',
            '%s, %s-jets, %s'%(tagger,flavour.lower(),wp.replace('FixedCutBEff_',''))+'%' + ' Single Cut OP',
            jet))
    
    #Ratio
    #ratio_central = []
    #for i in range(0,len(X_smooth_full)):
    #    r_central = Y_smooth_full[i] / Y_smooth[i]
    #    ratio_central.append(r_central)

    ratio = []
    for i in range(0,len(X_smooth_full)):
        diag_height = Y_smooth_up_full[i] - Y_smooth_down_full[i]
        full_height = Y_smooth_up[i] - Y_smooth_down[i]
        r = diag_height/full_height
        ratio.append(r)

        
    plt.figure(figsize=(15,8))
    gs = gridspec.GridSpec(2, 1,height_ratios=[3,1])
    plt.tight_layout()
    plt.subplot(gs[0])                
    plt.plot(X_smooth_full,Y_smooth_full,'g',label='diagonal covariance matrix (smoothing 0.74)')
    plt.plot(X_smooth_full,Y_smooth_up_full,'g',linewidth=0)
    plt.plot(X_smooth_full,Y_smooth_down_full,'g',linewidth=0)
    plt.plot(X_smooth,Y_smooth,'g',label='full covariance matrix (smoothing 0.74)',alpha=0.5)
    plt.plot(X_smooth,Y_smooth_up,'g',linewidth=0)
    plt.plot(X_smooth,Y_smooth_down,'g',linewidth=0)
    plt.errorbar(ptaverage, Y, [Y_err,Y_err], fmt='.k',markersize=10, label='Data')
    plt.text(22,maxi-0.01, textstr, fontsize = 20, verticalalignment='top',linespacing=2)
    
    plt.fill_between(np.array(X_smooth_full).ravel(),Y_smooth_down_full,Y_smooth_up_full,facecolor='g',alpha=0.4)
    plt.fill_between(np.array(X_smooth).ravel(),Y_smooth_down,Y_smooth_up,facecolor='g',alpha=0.2)
    plt.xlabel('Jet $p_T$ [GeV]',fontsize=20)
    plt.ylabel('$b$-jet tagging scale factor',fontsize=20)
    plt.xticks(fontsize=20)
    plt.yticks(fontsize=20)
    plt.legend(loc='upper right',fontsize=20)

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
            plt.xlim(20, 300) 
        
    plt.tight_layout()

    plt.subplot(gs[1])
    plt.plot(X_smooth,ratio,color='black')
    plt.ylim(0.95,1.05)
    plt.xticks(fontsize=20)
    plt.yticks(fontsize=20)
    plt.xlabel('Jet $p_T$ [GeV]',fontsize=20)
    plt.ylabel('Ratio of band sizes (diag/full)',fontsize=12)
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

    plt.axhline(y=1.0,color='k',linestyle='--')
    plt.xscale('log')


    plt.tight_layout()
    #plt.show()                                          
    plt.savefig('smoothing_diag_cov.png')                               
    
