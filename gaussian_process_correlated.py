#Script to plot histograms of smoothed/unsmoothed data from the CDI file 
#author: hayden.alexander.smith@cern.ch

import os, sys
import ROOT
import numpy as np
from matplotlib import gridspec
from matplotlib import pyplot as plt
import sklearn
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel, ConstantKernel as C
from scipy.interpolate import interp1d
import collections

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
                    
                    if tagger == 'MV2c10':
                        if jet == 'AntiKt4EMTopoJets':
                            if wp == 'FixedCutBEff_70':
                                if flavour == 'B':
                                    path = tagger + '/' + jet + '/' + wp + '/' + flavour + '/'
                                    
                                    f = ROOT.TFile('CalibrationResults/2017-21-13TeV-MC16-CDI_full_range.root', 'READ')
                                    container = f.GetKeyObject(path, 'default_SF')
                                    sf = container['result']
                                    sys = container['systematics']

                                    result = sf.ProjectionY('smoothed')

                                    cov = np.zeros([result.GetNbinsX(),result.GetNbinsX()])
                                    cor_cov = np.zeros([result.GetNbinsX(),result.GetNbinsX()])
                                    uncor_cov = np.zeros([result.GetNbinsX(),result.GetNbinsX()])

                                    keys = ['result', 'systematics']
                                    for key in keys: 
                                        isCorrelated = container.isBinCorrelated(key)
                                        h = container[key].ProjectionY('key')
                                        
                                        for covIndex in range(0,h.GetNbinsX()):
                                            for bin in range(0,h.GetNbinsX()):
                                                if h.IsBinOverflow(bin) or h.IsBinUnderflow(bin): continue
                                                average_error = (h.GetBinContent(bin) + h.GetBinError(bin))*.5
                                                if(isCorrelated):
                                                    for corcovIndex in range(0,h.GetNbinsX()):
                                                        for corbin in range(0,h.GetNbinsX()):
                                                            if h.IsBinOverflow(corbin) or h.IsBinUnderflow(corbin): continue
                                                            coraverage_error = (h.GetBinContent(corbin) + h.GetBinError(corbin))*.5
                                                            cor_cov[covIndex,corcovIndex] += average_error*coraverage_error
                                                        else:
                                                            uncor_cov[covIndex,covIndex] += average_error*average_error
                                                            
                                                            
                                    for covIndex in range(0,result.GetNbinsX()):    
                                        for bin in range(0,result.GetNbinsX()):
                                            if result.IsBinOverflow(bin) or result.IsBinUnderflow(bin): continue
                                            average_error = result.GetBinError(bin)
                                            uncor_cov[covIndex,covIndex] += average_error*average_error
                                            for row in range(0,len(cov)):
                                                for col in range(0,len(cov[row])):
                                                    cov[row,col] = cor_cov[row,col] + uncor_cov[row,col]
                                                    if (row != col): 
                                                        cov[col,row] = cov[row,col]
                                                        
                                                
                                    h1 = sf.ProjectionY('unsmoothed')
                                    h_sys1 = sys.ProjectionY('systematics_1')
                                    
                                    Y, Y_err, Y_err_sq, X = [], [], [], []
                                      
                                    for i in range(1,h1.GetNbinsX() + 1): #skip underflow bin                                                                                                      
                                        stat_error = h1.GetBinError(i)
                                        tot_error = ROOT.TMath.Sqrt(stat_error **2 + h_sys1.GetBinContent(i)**2)
                                        h1.SetBinError(i, tot_error)
                                           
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
                            
                                            
                                    for i in range(1,h1.GetNbinsX()+1):
                                        Y.append(h1.GetBinContent(i))
                                        sq = h1.GetBinError(i)*h1.GetBinError(i)
                                        Y_err.append(h1.GetBinError(i))
                                        Y_err_sq.append(sq)
                                        X.append(h1.GetBinCenter(i))
                                        
                                    X = np.array(X).reshape(-1,1)
                                    
                                    #kernel = C(1,(1e-5,1e5)) * RBF(0.5, (1e-3,1e3)) + WhiteKernel(0.1,(1e-4,1e-1))
                                    kernel = C(1,(1e-3,1e3)) + RBF(0.5,(1e-3,1e3))
                                    gp = GaussianProcessRegressor(kernel=kernel,alpha=np.array(Y_err_sq),n_restarts_optimizer=10,normalize_y=True)
                                    
                                    gp.fit(X, Y)

                                    for hyperparameter in kernel.hyperparameters: print(hyperparameter)
                                    
                                    y_pred, sigma = gp.predict(x, return_std=True)
                                    
                                    plt.figure(figsize=(15,8))
                                    plt.errorbar(X, Y, [Y_err,Y_err], fmt='.k',markersize=10, label='Data')
                                    plt.plot(x, y_pred, '-m', label='Gaussian Process smoothing')
                                    plt.fill(np.concatenate([x, x[::-1]]),
                                             np.concatenate([y_pred - 1. * sigma,
                                                             (y_pred + 1. * sigma)[::-1]]),
                                             alpha=.2, fc='m', ec='None')
                                    plt.xlabel('Jet $p_T$ [GeV]',fontsize=16)
                                    plt.ylabel('$b$-jet tagging scale factor',fontsize=16)
                                    plt.xticks(fontsize=14)
                                    plt.yticks(fontsize=14)
                                    plt.legend(loc='upper right')
                                    
                                    plt.ylim(0.85,1.15)
                                    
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
                                    plt.show()
                                    #print_path = 'output/GaussianProcessSmoothing/%s/'%tagger
                                    #if not os.path.isdir(print_path):
                                    #    os.makedirs(print_path)
                                    #plt.savefig(print_path + jet + '_' + wp + '_' + flavour + '.png')
                        
