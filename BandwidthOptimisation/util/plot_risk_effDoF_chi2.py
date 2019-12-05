#Script to plot the risk/effDoF/chi2 from smoothCalibrations.cxx
#Author: Hayden Smith (hayden.smith@physics.ox.ac.uk)

import os
import ROOT as rt
import numpy as np
import matplotlib.pyplot as plt


def plot_risk(path,tagger, jet, wp,flavour):
    if not os.path.exists(path+'optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root'):
        print "Something has gone wrong! Rerun smoothing to produce optimiseBandwidth+tagger+jet+flavour+wp.root files, or check they exist in the right place."
    else:
        f = rt.TFile.Open(path+'optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root')
        risk_gr = f.Get('c2_risk').GetListOfPrimitives().FindObject("Graph")
        print "Plotting risk for the "+flavour+"-jet "+wp+"% SF"
        pT,risk = [], []
        for i in list(risk_gr.GetX()):
            pT.append(i)
            
        for j in list(risk_gr.GetY()):
            risk.append(j)
            
        textstr = '\n'.join((
                r'$\mathbf{ATLAS}$ Internal',
                r'$\sqrt{s}= 13\ \mathrm{TeV}, 139\ \mathrm{fb}^{-1}$',
                '%s, %s-jets, %s'%(tagger,flavour.lower(),wp)+'%' + ' Single Cut OP',
                jet))
        
        plt.figure(figsize=(8.3333,6.25))
        maxi = risk[0] + 2
        plt.text((pT[0]+0.05), (risk[0]+1.8), textstr, fontsize = 14, verticalalignment='top',linespacing=2)
        plt.plot(pT,risk,color='#b38d47',linewidth=4)
        plt.ylim(0,maxi)
        plt.xlim(pT[len(pT)-1],pT[0])
        
        plt.xlabel('Bandwidth',fontsize=16,horizontalalignment='right', x=1.0)
        plt.ylabel('Risk',fontsize=16,horizontalalignment='right', y=1.0)
        plt.grid(linestyle='--')
        plt.tight_layout()
        print_path = 'plots_risk_effDoF/risk/'
        if not os.path.isdir(print_path):                                                                                                                                                                                                              \
                os.makedirs(print_path)                                                                                                                                                                                                             
        plt.savefig(print_path + 'risk_' + tagger + '_' + jet + '_' + wp + '_' + flavour + '.png')
        plt.clf()
        plt.cla()                                                                                                                                                                                                                                         
        plt.close()                                                                                                                                                                                                                             
        f.Close()
        

def plot_effDoF(path,tagger, jet, wp,flavour):
    if not os.path.exists(path+'optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root'):
        print "Something has gone wrong! Rerun smoothing to produce optimiseBandwidth+tagger+jet+flavour+wp.root files, or check they exist in the right place."
    else:
        f = rt.TFile.Open(path+'optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root')
        effDoF_gr = f.Get('c3_effDoF').GetListOfPrimitives().FindObject("Graph")
        print "Plotting effDoF for the "+flavour+"-jet "+wp+"% SF"
        pT, effDoF = [], []
        for i in list(effDoF_gr.GetX()):
            pT.append(i)
            
        for j in list(effDoF_gr.GetY()):
            effDoF.append(j)
            
        textstr = '\n'.join((
                r'$\mathbf{ATLAS}$ Internal',
                r'$\sqrt{s}= 13\ \mathrm{TeV}, 139\ \mathrm{fb}^{-1}$',
                '%s, %s-jets, %s'%(tagger,flavour.lower(),wp)+'%' + ' Single Cut OP',
                jet))
        
        plt.figure(figsize=(8.3333,6.25))
        maxi = effDoF[0] + 2
        plt.text((pT[0]+0.05), (effDoF[0]+1.8), textstr, fontsize = 14, verticalalignment='top',linespacing=2)
        plt.plot(pT,effDoF,color='#c00028',linewidth=4)
        plt.ylim(0,maxi)
        plt.xlim(pT[len(pT)-1],pT[0])
        
        plt.xlabel('Bandwidth',fontsize=16,horizontalalignment='right', x=1.0)
        plt.ylabel('Eff. DoF',fontsize=16,horizontalalignment='right', y=1.0)
        plt.grid(linestyle='--')
        plt.tight_layout()
        print_path = 'plots_risk_effDoF_chi2/effDoF/'
        if not os.path.isdir(print_path):
            os.makedirs(print_path)
        plt.savefig(print_path + 'effDoF_' + tagger + '_' + jet + '_' + wp + '_' + flavour + '.png')
        plt.clf()
        plt.cla()
        plt.close()
        f.Close()
        
def plot_chi2(path, tagger, jet, wp,flavour):    
    if not os.path.exists(path+'optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root'):
        print "Something has gone wrong! Rerun smoothing to produce optimiseBandwidth+tagger+jet+flavour+wp.root files, or check they exist in the right place."
    else:
        f = rt.TFile.Open(path+'optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root')
        chi2_gr = f.Get('c1_chi2').GetListOfPrimitives().FindObject("chi2")
        print "Plotting chi2 for the "+flavour+"-jet "+wp+"% SF"
        pT, chi2 = [], []
        for i in list(chi2_gr.GetX()):
            pT.append(i)
            
        for j in list(chi2_gr.GetY()):
            chi2.append(j)
            
        textstr = '\n'.join((
                r'$\mathbf{ATLAS}$ Internal',
                r'$\sqrt{s}= 13\ \mathrm{TeV}, 139\ \mathrm{fb}^{-1}$',
                '%s, %s-jets, %s'%(tagger,flavour.lower(),wp)+'%' + ' Single Cut OP',
                jet))

        plt.figure(figsize=(8.3333,6.25))
        maxi = chi2[0] + 2
        plt.text((pT[0]+0.05), (chi2[0]+1.8), textstr, fontsize = 14, verticalalignment='top',linespacing=2)
        plt.plot(pT,chi2,color='#c00028',linewidth=4)
        plt.ylim(0,maxi)
        plt.xlim(pT[len(pT)-1],pT[0])
        
        plt.xlabel('Bandwidth',fontsize=16,horizontalalignment='right', x=1.0)
        plt.ylabel('#chi^{2}',fontsize=16,horizontalalignment='right', y=1.0)
        plt.grid(linestyle='--')
        plt.tight_layout()
        print_path = 'plots_risk_effDoF_chi2/chi2/'
        if not os.path.isdir(print_path):
            os.makedirs(print_path)
        plt.savefig(print_path + tagger + '_' + jet + '_' + wp + '_' + flavour + '.png')
        plt.clf()
        plt.cla()
        plt.close()
        f.Close()
        
