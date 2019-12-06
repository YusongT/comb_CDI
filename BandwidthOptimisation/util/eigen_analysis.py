#Script to plot 2D histograms of the eigenvectors and eigenvalues from the statistical covariance matrices built for the DL1 b/c/light-jet SFs 
#Author: Hayden Smith (hayden.smith@physics.ox.ac.uk)

from scipy import linalg
import os
from matplotlib import pyplot as plt
import numpy as np
import seaborn.apionly as sns
#sns.set()

def build_eigenVals(w):
    eigenVals = []
    for bini in range(len(w)):
        rows_diag = []
        for binj in range(len(w)):
            if bini==binj:
                rows_diag.append(w[bini])
            else:
                rows_diag.append(0)
        eigenVals.append(rows_diag)
        
    for bini in range(len(eigenVals)):
        for binj in range(len(eigenVals[bini])):
            if (abs(eigenVals[bini][binj])) < 1e-09:
                eigenVals[bini][binj] = 0
            else:
                continue

    return eigenVals


def plot_eigenVals(w,flavour=str(),wp=str()):    
    label = []
    if flavour=="B":
        label = ('1','2','3','4','5','6','7','8','9')
    elif flavour=="C" or "Light":
        label = ('1','2','3','4')
    plt.figure(figsize=(12,10))
    ax=sns.heatmap(w, cmap="OrRd", linewidth=0.5,annot=True,fmt='.3g')
    ax.yaxis.set_tick_params(rotation=0)
    ax.set_xticklabels(label)
    ax.set_yticklabels(label)
    plt.ylabel("$p_{T}$ bin index",horizontalalignment='right',y=1.0,fontsize=20)
    plt.xlabel("$p_{T}$ bin index",horizontalalignment='right',x=1.0,fontsize=20)
    plt.title("EIGENVALUES: DL1/EMPFlowJets_BTagging201810/"+wp+"%/"+flavour,fontsize=20)
    plt.tight_layout()
    print_path = 'plots_eigen_analysis/'
    if not os.path.isdir(print_path):
        os.makedirs(print_path)
    plt.savefig(print_path + "eigenValues_DL1_AntiKt4EMPFlowJets_BTagging201810_"+flavour+"_"+wp+".png")                                                                                                                                                                   
    plt.clf()
    plt.close()


def plot_eigenVectors(w,flavour=str(),wp=str()):
    label = []
    if flavour=="B":
        label = ('1','2','3','4','5','6','7','8','9')
    elif flavour=="C" or "Light":
        label = ('1','2','3','4')
    plt.figure(figsize=(12,10))
    ax=sns.heatmap(w, cmap="OrRd", linewidth=0.5,annot=True,fmt='.3g')
    ax.yaxis.set_tick_params(rotation=0)
    ax.set_xticklabels(label)
    ax.set_yticklabels(label)
    plt.ylabel("$p_{T}$ bin index",horizontalalignment='right',y=1.0,fontsize=20)
    plt.xlabel("$p_{T}$ bin index",horizontalalignment='right',x=1.0,fontsize=20)
    plt.title("EIGENVECTORS: DL1/EMPFlowJets_BTagging201810/"+wp+"%/"+flavour,fontsize=20)
    plt.tight_layout()
    print_path = 'plots_eigen_analysis/'
    if not os.path.isdir(print_path):
        os.makedirs(print_path)
    plt.savefig(print_path + "eigenVectors_DL1_AntiKt4EMPFlowJets_BTagging201810_"+flavour+"_"+wp+".png")
    plt.clf()
    plt.close()

