#Script to build the statistical covariance matrices for DL1 b/c/light-jet SFs from the text inputs and save in arrays so they can be used in the calculation of risk and effDoF in smoothCalibrations.cxx
#Author: Hayden Smith (hayden.smith@physics.ox.ac.uk)

import os, sys, glob
from matplotlib import pyplot as plt
import re
import numpy as np
import seaborn as sns
sns.set()

bins =r"bin\((.+),(.+)\) \{ (.+) \}"
centval =r"central_value\((.+?),(.+?)\)"
syst =r"sys\((.+?),(.+?)\)"
stat_np=r"_stat_np_\d+"

flavours=['B','C','Light']
wps=['60','70','77','85']


def process_text(text):
    ret = ' '.join(text.split())
    ret = ret.replace('bin','\nbin')
    return ret

def build_covariance_matrix_B(wp=str()):
    
    text_input = "../CalibrationResults/analyses/2017-21-13TeV/bjets/ttbar_pdf/btag_ttbarPDF_data15161718_21.2.5X_v1.0_DL1_FixedCutBEff_"+wp+"_AntiKt4EMPFlowJets_BTagging201810.txt"
    
    with open(text_input,'r') as input_file:
        text = process_text(input_file.read())

    statNP_Matrix = []

    match_bins = re.findall(bins,text)
    
    for bin in range(len(match_bins)):
        row = []
        m = match_bins[bin][2]
        stats = re.findall(syst,m)
        central_value = re.findall(centval,m)
        match_stat_np = re.findall(stat_np,str(stats))
        
        for i in range(0,len(stats)):
            for j in range(0,len(match_stat_np)):
                if ("FT_EFF_b-PDF_stat_np_"+str(j) == stats[i][0]):
                    row.append(float(central_value[0][0])*(float(stats[i][1].replace('%',''))/100))
                    
        statNP_Matrix.append(row)

    print_path = 'covariance_matrices/'
    if not os.path.isdir(print_path):
        os.makedirs(print_path)
    with open('covariance_matrices/CovMatrix_B_'+wp+'.txt','w') as output:
        CovMatrix = []
        for bini in range(len(statNP_Matrix)):
            row = []
            for binj in range(len(statNP_Matrix)):
                sum_ij = 0
                for k in range(len(match_stat_np)-1):
                    sum_ij += float(statNP_Matrix[bini][k])*float(statNP_Matrix[binj][k])

                row.append(sum_ij)
                output.write('{0}\n'.format(sum_ij))
            output.write('---\n')
            CovMatrix.append(row)
    
    return CovMatrix


def build_covariance_matrix_Light(wp=str()):
    
    text_input = "../CalibrationResults/analyses/2017-21-13TeV/ljets/negative_tags/NegTagZjets_AntiKt4EMPFlowJets_201810_DL1_FixedCutBEff_"+wp+"_CDI_v5.txt"

    with open(text_input,'r') as input_file:
        text = process_text(input_file.read())
        
    central_vals = []
    central_vals_err = []
    statNP_Matrix = []

    match_bins = re.findall(bins,text)
    for bin in range(len(match_bins)):
        row = []
        m = match_bins[bin][2]
        central_value = re.findall(centval,m)
        central_vals.append(central_value[0][0])
        central_vals_err.append(central_value[0][1])
        
    print_path = 'covariance_matrices/'
    if not os.path.isdir(print_path):
        os.makedirs(print_path)
    with open('covariance_matrices/CovMatrix_Light_'+wp+'.txt','w') as output:
        CovMatrix = []
        for bini in range(4):
            row = []
            for binj in range(4):
                if bini==binj:
                    sum_ij = (float(central_vals[bini])*(float(central_vals_err[bini].replace('%',''))/100))
                else: 
                    sum_ij = 0
                    
                row.append(sum_ij)
                output.write('{0}\n'.format(sum_ij))
            output.write('---\n')
            CovMatrix.append(row)

    return CovMatrix
    

def build_covariance_matrix_C(wp=str()):
    
    text_input = "../CalibrationResults/analyses/2017-21-13TeV/cjets/ttbarC/ttbarC_DL1FixedCutBEff_AntiKt4EMPFlowJets_201810_"+wp+"_4bins_15_18_19Jun19.txt"
    
    with open(text_input,'r') as input_file:
        text = process_text(input_file.read())

    statNP_Matrix = []

    match_bins = re.findall(bins,text)
    for bin in range(len(match_bins)):
        row = []
        m = match_bins[bin][2]
        stats = re.findall(syst,m)
        central_value = re.findall(centval,m)
        match_stat_np = re.findall(stat_np,str(stats))
        
        for i in range(len(stats)):
            for j in range(0,21):
                if "l_stat_np_"+str(j) or "c_stat_np_"+str(j) == stats[i][0]:
                    row.append(float(central_value[0][0])*(float(stats[i][1].replace('%',''))/100))
        
        statNP_Matrix.append(row)
    
    print_path = 'covariance_matrices/'
    if not os.path.isdir(print_path):
        os.makedirs(print_path)
    with open('covariance_matrices/CovMatrix_C_'+wp+'.txt','w') as output:
        CovMatrix = []
        for bini in range(len(statNP_Matrix)):
            row = []
            for binj in range(len(statNP_Matrix)):
                sum_ij = 0
                for k in range(len(match_stat_np)-1):
                    sum_ij += float(statNP_Matrix[bini][k])*float(statNP_Matrix[binj][k])

                row.append(sum_ij)
                output.write('{0}\n'.format(sum_ij))
            output.write('---\n')
            CovMatrix.append(row)

    return CovMatrix
    
def plot_covariance_matrix(CovMatrix,flavour=str(),wp=str()):
    label = []
    if flavour=="B":
        label = ('1','2','3','4','5','6','7','8','9')   
    elif flavour=="C" or "Light":
        label = ('1','2','3','4')

    plt.figure(figsize=(12,10))
    ax=sns.heatmap(CovMatrix, cmap="OrRd", linewidth=0.5,annot=True,fmt='.3g')
    ax.yaxis.set_tick_params(rotation=0)
    ax.set_xticklabels(label)
    ax.set_yticklabels(label)
    plt.ylabel("$p_{T}$ bin index",horizontalalignment='right',y=1.0,fontsize=20)
    plt.xlabel("$p_{T}$ bin index",horizontalalignment='right',x=1.0,fontsize=20)
    plt.title("DL1/EMPFlowJets_BTagging201810/"+wp+"%/"+flavour,fontsize=20)
    plt.tight_layout()

    print_path = 'plots_covariance_matrices/'
    if not os.path.isdir(print_path):
        os.makedirs(print_path)
    plt.savefig(print_path + 'covariance_matrix_DL1_'+wp+'%_'+flavour+'_plot.png')
    plt.clf()
    plt.close()


if __name__ == '__main__':
    
    for wp in wps:
        
        print " "
        print "------------------------------------------------------"
        print "BUILDING COVARIANCE MATRICES" 
        print "------------------------------------------------------"
        print "Building covariance matrix for the b-jet "+wp+"% SF"
        b = build_covariance_matrix_B(wp)
        print "------------------------------------------------------"
        print "Building covariance matrix for the c-jet "+wp+"% SF"
        c = build_covariance_matrix_C(wp)
        print "------------------------------------------------------"
        print "Building covariance matrix for the light-jet "+wp+"% SF"
        l = build_covariance_matrix_Light(wp)
        print "------------------------------------------------------"
        print " "
        print "------------------------------------------------------"
        print "PLOTTING COVARIANCE MATRICES"
        print "------------------------------------------------------"
        print "Plotting covariance matrix for the b-jet "+wp+"% SF"
        plot_covariance_matrix(b, "B", wp)
        print "------------------------------------------------------"
        print "Plotting covariance matrix for the c-jet "+wp+"% SF"
        plot_covariance_matrix(c, "C", wp)
        print "------------------------------------------------------"
        print "Plotting covariance matrix for the light-jet "+wp+"% SF"
        plot_covariance_matrix(l, "Light", wp)
        print "------------------------------------------------------"
        print " " 
