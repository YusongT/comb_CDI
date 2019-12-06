#Script to find the optimal bandwidth
#Author: Hayden Smith (hayden.smith@physics.ox.ac.uk)
import sys
sys.path.insert(0,r'/util')

from util import build_covariance_matrices
from util import eigen_analysis
from util import plot_risk_effDoF_chi2
from scipy import linalg
import numpy as np
import os
import argparse
import ROOT as rt

flavours=['B','C','Light']
wps=['60','70','77','85']

parser = argparse.ArgumentParser()
parser.add_argument('--cov', default=False, action='store_true',help='Build the covariance matrices and plot their eigenvectors/eigenvalues')
parser.add_argument('--cov_off', dest='cov',action='store_false')
parser.add_argument('--plots', default=False, action='store_true', help='Plot risk/effDoF/chi2, true or false')
parser.add_argument('--plots_off', dest='plots', action='store_false')
parser.add_argument('--optimise', default=False,action='store_true',help='Optimise the bandwidth, true or false') 
parser.add_argument('--optimise_off',dest='optimise',action='store_false')
args = parser.parse_args() 

if __name__=='__main__':
    
    print " "
    if args.cov==False:
        print "--cov=FALSE: Not building covariance matrices or doing the eigenanalysis"
        print "---------------------------------------------------------------------------------"
    else:
        print " "
        print "---------------------------------------------------------------------------------"
        print "Building covariance matrices and running eigen analysis (this might take a while)"
        print "---------------------------------------------------------------------------------"
        for wp in wps:
            if os.path.exists('covariance_matrices/CovMatrix_B'+'_'+wp+'.txt'):
                print "Covariance matrix and eigen analysis already complete!"
            else:
                print "Running for the b-jet "+wp+"% SF"
                b = build_covariance_matrices.build_covariance_matrix_B(wp)
                build_covariance_matrices.plot_covariance_matrix(b, "B", wp)
                eigenVals, eigenVecs = linalg.eigh(np.array(b))
                eigenVal_matrix = eigen_analysis.build_eigenVals(eigenVals)
                eigen_analysis.plot_eigenVals(eigenVal_matrix,"B",wp)
                eigen_analysis.plot_eigenVectors(eigenVecs,"B",wp)
                eigenVals, eigenVecs = [],[]
                
            if os.path.exists('covariance_matrices/CovMatrix_C'+'_'+wp+'.txt'):
                print "Covariance matrix and eigen analysis already complete!"
            else:
                print "Running for the c-jet "+wp+"% SF"
                c = build_covariance_matrices.build_covariance_matrix_C(wp)
                build_covariance_matrices.plot_covariance_matrix(c, "C", wp)
                eigenVals, eigenVecs = linalg.eigh(np.array(c))
                eigenVal_matrix = eigen_analysis.build_eigenVals(eigenVals)
                eigen_analysis.plot_eigenVals(eigenVal_matrix,"C",wp)
                eigen_analysis.plot_eigenVectors(eigenVecs,"C",wp)
                eigenVals, eigenVecs = [],[]
            if os.path.exists('covariance_matrices/CovMatrix_Light'+'_'+wp+'.txt'):
                print "Covariance matrix and eigen analysis already complete!"
            else:
                print "Running for the light-jet "+wp+"% SF"
                l = build_covariance_matrices.build_covariance_matrix_Light(wp)
                build_covariance_matrices.plot_covariance_matrix(l, "Light", wp)
                eigenVals, eigenVecs = linalg.eigh(np.array(l))
                eigenVal_matrix = eigen_analysis.build_eigenVals(eigenVals)
                eigen_analysis.plot_eigenVals(eigenVal_matrix,"Light",wp)
                eigen_analysis.plot_eigenVectors(eigenVecs,"Light",wp)
            print "----------------------------------------------------------------------------"
    
    print " "    
    if args.plots==False:
        print "--plots=FALSE: Not plotting risk/effDoF/chi2"
        print "----------------------------------------------------------------------------"
    else:
        print " "
        print "PLOTTING RISK/EFF DOF/CHI2"
        print "---------------------------------------------"
        for flavour in flavours:
            for wp in wps:
                plot_risk_effDoF_chi2.plot_risk('../PostProcessingTools/scripts/','DL1','AntiKt4EMPFlowJets_BTagging201810',wp,flavour)
                plot_risk_effDoF_chi2.plot_effDoF('../PostProcessingTools/scripts/','DL1','AntiKt4EMPFlowJets_BTagging201810',wp,flavour)
                plot_risk_effDoF_chi2.plot_chi2('../PostProcessingTools/scripts/','DL1','AntiKt4EMPFlowJets_BTagging201810',wp,flavour)
                print "----------------------------------------------------------------------------"

    print ""
    if args.optimise==False:
        print "--optimise=FALSE: Not optimising bandwidth"
        print "------------------------------------------"
    else:
        print "OPTIMISING BANDWIDTH"
        print "------------------------------------------------------"
        for flavour in flavours:
            optimal_bandwidths = []
            for wp in wps:
                if not os.path.exists('../PostProcessingTools/scripts/optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root'):
                    print "Something has gone wrong! Rerun smoothing to produce optimiseBandwidth+tagger+jet+flavour+wp.root files, or check they exist in the right place."
                else:
                    f = rt.TFile.Open('../PostProcessingTools/scripts/optimiseBandwidth_DL1_AntiKt4EMPFlowJets_BTagging201810_'+wp+'_'+flavour+'.root')
                    gr = f.Get('c2_risk').GetListOfPrimitives().FindObject('Graph')
                    
                    Xr,Yr = [], []
                    for i in list(gr.GetX()):
                        Xr.append(i)
                        
                    for j in list(gr.GetY()):
                        Yr.append(j)
                        
                    for el in range(0,len(Yr)):
                        if Yr[el] == min(Yr):
                            optimal_bandwidths.append(Xr[el])
                            
                    f.Close()
                    
            optimal_bw = (sum(optimal_bandwidths))/(len(optimal_bandwidths))
            print ("The optimal bandwidth for the "+flavour+"-jet SF set (60%/70%/77%/85% WPs) is \t---> {0}".format(round(optimal_bw,1)))

    print "---------------------------------------------------------"
    print "Finishing....."
    print "---------------------------------------------------------"

                    
