#Script to plot histograms of smoothed/unsmoothed data from the CDI file 
#author: hayden.alexander.smith@cern.ch

import os, sys
import ROOT
import numpy as np
from matplotlib import gridspec
from matplotlib import pyplot as plt
import sklearn
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel as C
from scipy.interpolate import interp1d
import collections

from ROOT.Analysis import CalibrationDataHistogramContainer

ROOT.gROOT.ProcessLine('.L /home/haydensmith/atlas_style/AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L /home/haydensmith/atlas_style/AtlasLabels.C')
ROOT.gROOT.ProcessLine('.L /home/haydensmith/atlas_style/AtlasUtils.C')

ROOT.SetAtlasStyle()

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

taggers = ['MV2c10', 'DL1']

jet_collections = []
jet_collections.append("AntiKt4EMTopoJets")
jet_collections.append("AntiKtVR30Rmax4Rmin02TrackJets")

wpoints = []
wpoints.append("FixedCutBEff_60")
wpoints.append("FixedCutBEff_70")
wpoints.append("FixedCutBEff_77")
wpoints.append("FixedCutBEff_85")

flavours = []
flavours.append("B")
flavours.append("C")                                                                                                                                               
flavours.append("Light")

if __name__ == '__main__':

    for tagger in taggers:
        for jet in jet_collections:
            for wp in wpoints:
                for flavour in flavours:
                    
                    #if tagger == 'MV2c10':
                    #    if jet == 'AntiKt4EMTopoJets':
                    #        if wp == 'FixedCutBEff_70':
                    #            if flavour == 'B':
                    path = tagger + '/' + jet + '/' + wp + '/' + flavour + '/'
                    
                    f = ROOT.TFile('../../comb_CDI/CalibrationResults/2017-21-13TeV-MC16-CDI_order_1_smoothing_0.74_ptbins_300.root','READ')
                    container = f.GetKeyObject(path,'default_SF')
                    sf = container['result']
                    tot_sys = container['systematics']
                    
                    h = sf.ProjectionY('smoothed')
                    h_sys = tot_sys.ProjectionY('systematics')
                    h_sys_up = h.Clone('h_sys_up')
                    h_sys_down = h.Clone('h_sys_down')
                    h_sys_up.Add(h_sys)
                    h_sys_down.Add(h_sys,- 1)

                    g = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_full_range.root', 'READ')
                    container_1 = g.GetKeyObject(path, 'default_SF')
                    sf_1 = container_1['result']
                    tot_sys_1 = container_1['systematics']
                    
                    h_1 = sf_1.ProjectionY('unsmoothed')
                    h_sys_1 = tot_sys_1.ProjectionY('systematics_1')
                    
                    maxi = 1.2*h_sys_up.GetMaximum()
                    mini = 0.95 *h_sys_down.GetMinimum()
                    
                    X_smooth, Y_smooth,Y_smooth_up,Y_smooth_down  = [], [], [], []
                                    
                    for i in range(1,h.GetNbinsX()+1):
                        Y_smooth.append(h.GetBinContent(i))
                        Y_smooth_up.append(h_sys_up.GetBinContent(i))
                        Y_smooth_down.append(h_sys_down.GetBinContent(i))
                        X_smooth.append(h.GetBinCenter(i))
                        
                    for i in range(1,h_1.GetNbinsX() + 1): #skip underflow bin
                        stat_error = h_1.GetBinError(i)
                        tot_error = ROOT.TMath.Sqrt(stat_error **2 + h_sys_1.GetBinContent(i)**2)
                        h_1.SetBinError(i, tot_error)
                        
                    Y, Y_err, Y_err_sq, X = [], [], [], []
                                    
                    if jet == 'AntiKt4EMTopoJets':
                        if flavour == 'B':
                            x = np.atleast_2d(np.linspace(20,600,300)).T 
                        if flavour == 'C':
                                x = np.atleast_2d(np.linspace(20,250,300)).T
                        if flavour == 'Light':
                                    x = np.atleast_2d(np.linspace(20,300,300)).T
                            
                    if tagger == 'AntiKtVR30Rmax4Rmin02TrackJets':
                        if flavour == 'B':
                            x = np.atleast_2d(np.linspace(20,250,300)).T
                        if flavour == 'C':
                            x = np.atleast_2d(np.linspace(20,140,300)).T
                        if flavour == 'Light':
                            x = np.atleast_2d(np.linspace(20,300,300)).T
                            
                            
                    for i in range(1,h_1.GetNbinsX()+1):
                        Y.append(h_1.GetBinContent(i))
                        sq = h_1.GetBinError(i)*h_1.GetBinError(i)
                        Y_err.append(h_1.GetBinError(i))
                        Y_err_sq.append(sq)
                        X.append(h_1.GetBinCenter(i))
                        
                    X = np.array(X).reshape(-1,1)
                        
                    kernel = C(1,(1e-5,1e5)) * RBF(0.5, (1e-3,1e3))
                    for hyperparameter in kernel.hyperparameters: print(hyperparameter)
                    
                    gp = GaussianProcessRegressor(kernel=kernel,alpha=np.array(Y_err_sq),n_restarts_optimizer=10)
                    gp.fit(X, Y)
                    
                    y_pred, sigma = gp.predict(x, return_std=True)

                    
                    #Ratio
                    ratio = []
                    for i in range(0,len(x)):
                        smoothed_height = Y_smooth_up[i] - Y_smooth_down[i]
                        gp_height = y_pred[i] + 1*sigma[i] - (y_pred[i]-1*sigma[i])
                        r = gp_height/smoothed_height
                        ratio.append(r)

                    textstr = '\n'.join((
                            'ATLAS Work in Progress',
                            r'$\sqrt{s}= 13\ \mathrm{TeV}, 80.5\ \mathrm{fb}^{-1}$',
                            '%s, %s-jets, %s'%(tagger,flavour.lower(),wp.replace('FixedCutBEff_',''))+'%' + ' Single Cut OP',
                            jet))

                    plt.figure(figsize=(15,8))
                    gs = gridspec.GridSpec(2, 1, height_ratios=[3, 1])
                    plt.subplot(gs[0])
                    plt.plot(X_smooth,Y_smooth,'green',label='LPKE smoothing')
                    plt.plot(X_smooth,Y_smooth_up,'green',linewidth=0)
                    plt.plot(X_smooth,Y_smooth_down,'green',linewidth=0)

                    plt.text(35,maxi-0.01, textstr, fontsize = 20, verticalalignment='top',linespacing=1.5)
                    
                    plt.fill_between(np.array(X_smooth).ravel(),Y_smooth_down,Y_smooth_up,facecolor='green',alpha=0.2)
                    
                    plt.errorbar(X, Y, [Y_err,Y_err], fmt='.k',markersize=10, label='Data')
                    plt.plot(x, y_pred, '-m', label='Gaussian Process smoothing')
                    plt.fill(np.concatenate([x, x[::-1]]),
                             np.concatenate([y_pred - 1. * sigma,
                                             (y_pred + 1. * sigma)[::-1]]),
                             alpha=.2, fc='m', ec='None')
                    plt.xlabel('Jet $p_T$ [GeV]',fontsize=22)
                    plt.ylabel('$b$-jet tagging scale factor',fontsize=22)
                    plt.xticks(fontsize=20)
                    plt.yticks(fontsize=20)
                    plt.legend(loc='upper right',fontsize=20)
                    
                    plt.ylim(mini,maxi)
                    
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
                            
                    plt.subplot(gs[1])
                    plt.plot(x,ratio,color='black')
                    plt.ylim(0,2.5)
                    plt.xticks(fontsize=20)
                    plt.yticks(fontsize=20)
                    plt.xlabel('Jet $p_T$ [GeV]',fontsize=20)
                    plt.ylabel('Ratio of band sizes',fontsize=20)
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
                    
                    plt.tight_layout()
                    #plt.show()
                    print_path = 'output/GaussianProcessSmoothing/%s/'%tagger
                    if not os.path.isdir(print_path):
                        os.makedirs(print_path)
                    plt.savefig(print_path + jet + '_' + wp + '_' + flavour + '.png')
                        
