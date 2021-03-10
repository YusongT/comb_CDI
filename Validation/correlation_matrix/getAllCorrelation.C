// To do: Recheck the assignment of histSF and histEigen. 
//
// Note: uncertainty naming convention is handled by the following
// few lines code, one could remove them once uncertainty naming
// convention accross different jet collections becomes the same.
// if(fullUncList[i].rfind("FT_EFF_", 0) != 0){
//    fullUncList[i] = "FT_EFF_" + fullUncList[i];
//  }
//
// Assumption: Here in thie code assuming fixed cut WP only depends on pt

/*
  Copyright (C) 2002-2017 CERN for the benefit of the ATLAS collaboration
*/

/*
  Author:  Yan Ke
  Purpose: Make a plot of correlation matrix between different flavour tagging setup(CDI_file/tagger/jetCollection/workingPoint/flavour)
  Created: Tue Dec 15 18:02:57 CET 2020
  Usage: 
  
    root -l 
    []  gSystem -> Load("libCalibrationDataInterface.so");
    [] .L TestInterface.C+
    [] getAllCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, OperationPoint1,
		                      cdiFileName2, jetAuthor2, TaggerToUse2, OperationPoint2)

    Example input parameter:
    cdiFileName1 = "2017-21-13TeV-MC16-CDI-2019-07-30_v1_CustomMaps_bugfree.root";
    jetAuthor1 = "AntiKt4EMTopoJets";
    TaggerToUse1 = "MV2c10";
    OperationPoint1 = "FixedCutBEff_70";
    cdiFileName2 = "2017-21-13TeV-MC16-CDI-2019-07-30_v1_CustomMaps_bugfree.root";
    jetAuthor2 = "AntiKt4EMPFlowJets";
    TaggerToUse2 = "MV2c10";
    OperationPoint2 = "FixedCutBEff_70";
    This would loop over all flavour for 2 sets of flavour tagging setup.
    (i.e. loop over BB, CC, TT, Light Light)
    cdi files need to be in the same directory with the script.
    
    One can also run function to get a single correlation matrix:
    [] getAllCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, OperationPoint1, label1,
		                      cdiFileName2, jetAuthor2, TaggerToUse2, OperationPoint2, label2,
		                      do_coarse, axis_vec1, axis_vec2)
    Here the additional parameter "label" is the flavour for each FTAG setup.(B,C,T,Light)
    if you want to get coarse binning, set do_coarse as ture and provide std::vector<Double_t>
    as new coarse axis binning for each flavour tagging setup. If do_coarse, axis_vec are
    not provided, function will provide correlation matrix based on smoothed calibration
    uncertainty. For getAllCorrelation(), all correlation matrix produced are based on
    smoothed uncertainty.
*/

#include "CalibrationDataInterface/CalibrationDataInterfaceBase.h"
#include "CalibrationDataInterface/CalibrationDataInterfaceROOT.h"

#include <iostream>
#include <string>
#include <vector>
#include <utility>
#include <math.h> 
#include <bits/stdc++.h> 
#include <sys/stat.h> 
#include <sys/types.h> 

using std::cout;
using std::cerr;
using std::endl;

#include "TObjString.h"
#include "TObjArray.h"
#include "TFile.h"
#include "TStyle.h"
#include "TSystem.h"
#include "TH1D.h"
#include "TH2D.h"
#include "TF2.h"
#include "TF1.h"
#include "TString.h"
#include "TCanvas.h"
#include "TMatrixD.h"

bool fetchUncertainties(std::string envFileName, std::string jetAuthor, std::string TaggerToUse, std::string OperationPoint, std::string label, std::vector<TH1*> &originSF_hvec, std::vector<TString> &uncList) 
{
  Analysis::CalibrationDataInterfaceROOT *m_btagCalib = 0;
  // btag Calib interface
  cout << "Initialising the first btag calib with " << TaggerToUse.c_str() << endl;
  m_btagCalib = new Analysis::CalibrationDataInterfaceROOT(TaggerToUse, envFileName);

  // List all of the uncertainty names and
  std::vector<std::string> fullUncList =  m_btagCalib -> listScaleFactorUncertainties(jetAuthor, label, OperationPoint);
  for (unsigned int i = 0; i < fullUncList.size(); i++){
    if (fullUncList.at(i) == "ReducedSets" ||
	fullUncList.at(i) == "MChadronisation" ||
	fullUncList.at(i) == "extrapolation" ||
	fullUncList.at(i)== "comment"||
	fullUncList.at(i) == "result" ||
	fullUncList.at(i) == "systematics"||
	fullUncList.at(i) == "MCreference" ||
	fullUncList.at(i) == "excluded_sets"||
	fullUncList.at(i) == "combined"||
	fullUncList.at(i) == "statistics"){
      continue;
    }
        
    auto temp = m_btagCalib->getShiftedScaleFactors (jetAuthor, label, OperationPoint, fullUncList.at(i), 1);
    auto nominal = m_btagCalib->getBinnedScaleFactors(jetAuthor, label, OperationPoint);
    TH1* hunc = (TH1*) temp->Clone();
    hunc->Add(nominal, -1);
    
    int nx = hunc->GetNbinsX();
    int ny = hunc->GetNbinsY();
    int nz = hunc->GetNbinsZ();
    Int_t bin = 0;
    bool retain = false; // Retain the histogram?
    
    // discard empty histograms
    // Read all bins without underflow&overflow
    for(int binx = 1; binx <= nx; binx++){ // outer for loop
      for(int biny = 1; biny <= ny; biny++){
	for(int binz = 1; binz <= nz; binz++){
	  bin = hunc->GetBin(binx, biny, binz);  
	  if (fabs(hunc->GetBinContent(bin)) > 1E-20){
	    retain = true;
	    break;
	  }// end if
	}
	if (retain) break;
      }
      if (retain) break;
    }// End outer for loop

    if (!retain){
      std::cout<<"uncertainty: "<<fullUncList.at(i)<<" is discarded."<<std::endl;
      continue; // discard the vector
    }

    // stony brook debug make some unc naming convention consistent.
    if(fullUncList[i].rfind("FT_EFF_", 0) != 0){
      fullUncList[i] = "FT_EFF_" + fullUncList[i];
    }
    
    // If retain, store histogram and unc name into vector list.
    uncList.push_back(fullUncList.at(i));
    originSF_hvec.push_back(hunc);

  } // End uncertainties list loop
  return true;
}

std::string number_to_string(Double_t number){
  std::string num_str = std::to_string(number).substr(0,4);
  // if number end with '.' then remove '.' in the end
  if(num_str[num_str.size()-1] == '.')
    num_str = num_str.substr(0, num_str.size()-1);
  // if number end with '.0' then remove '.0' in the end
  else if(num_str[num_str.size()-1] == '0' && num_str[num_str.size()-2] == '.')
    num_str = num_str.substr(0, num_str.size()-2);
  return num_str;
}

void write_one_axis_bin_label(TH2D& corrMatHist, TH1* originSF, char axis, bool do_coarse){
  if(axis !='x' && axis != 'y'){
    cout<<"ERROR! The axis should be either x or y!"<<endl;
    return;
  }
  int nx1 = originSF->GetNbinsX();
  int ny1 = originSF->GetNbinsY();
  int nz1 = originSF->GetNbinsZ();
  // Write bin label of x axis:
  TAxis* xAxis = (TAxis*)originSF->GetXaxis()->Clone();
  TAxis* yAxis = (TAxis*)originSF->GetYaxis()->Clone();
  TAxis* zAxis = (TAxis*)originSF->GetZaxis()->Clone();
  int corrMatHistIndex = 1;
  
  // if original uncertainty hist is one dimensional histogram (probably FixedCut tagging)
  
  if (!do_coarse &&(
      (nx1 == 1 && ny1 == 1)||
      (nx1 == 1 && nz1 == 1)||
      (ny1 == 1 && nz1 == 1))){
    TH2D* corrMatHistPtr;
    corrMatHistPtr = &corrMatHist;
    // Copy axis structure from original uncertianty hist to corrMatHist
    if (nx1 > 1){
      if(axis == 'x') xAxis->Copy(*dynamic_cast<TObject*>(corrMatHist.GetXaxis()));
      if(axis == 'y') xAxis->Copy(*dynamic_cast<TObject*>(corrMatHist.GetYaxis()));
    }
    if (ny1 > 1){
      if(axis == 'x') yAxis->Copy(*dynamic_cast<TObject*>(corrMatHist.GetXaxis()));
      if(axis == 'y') yAxis->Copy(*dynamic_cast<TObject*>(corrMatHist.GetYaxis()));
    }
    if (nz1 > 1){
      if(axis == 'x') zAxis->Copy(*dynamic_cast<TObject*>(corrMatHist.GetXaxis()));
      if(axis == 'y') zAxis->Copy(*dynamic_cast<TObject*>(corrMatHist.GetYaxis()));
    }
    return;
  }
  
  // if original uncertainty hist dimension > 1 (probably Continuous tagging)
  for(int nx = 1; nx <= nx1; nx++)
    for(int ny = 1; ny <= ny1; ny++)
      for(int nz = 1; nz <= nz1; nz++){
	std::string binLabel = "";
	if(nx1 > 1){
	  // substr trucate the string left only 4 chars in string
	  binLabel += number_to_string(xAxis->GetBinLowEdge(nx));
	  binLabel += "<";
	  binLabel += xAxis->GetTitle();
	  binLabel += "<";
	  binLabel += number_to_string(xAxis->GetBinUpEdge(nx));
	  binLabel += ", ";
	}
	if(ny1 > 1){
	  binLabel += number_to_string(yAxis->GetBinLowEdge(ny));
	  binLabel += "<";
	  binLabel += yAxis->GetTitle();
	  binLabel += "<";
	  binLabel += number_to_string(yAxis->GetBinUpEdge(ny));
	  binLabel += ", ";
	}
	if(nz1 > 1){
	  binLabel += number_to_string(zAxis->GetBinLowEdge(nz));
	  binLabel += "<";
	  binLabel += zAxis->GetTitle();
	  binLabel += "<";
	  binLabel += number_to_string(zAxis->GetBinUpEdge(nz));
	  //binLabel += ", ";
	}
	if(binLabel[binLabel.size()-2] == ',' && binLabel[binLabel.size()-1] == ' ')
	  binLabel = binLabel.substr(0, binLabel.size()-2);
	if(axis == 'x')
	  corrMatHist.GetXaxis()->SetBinLabel(corrMatHistIndex,binLabel.c_str());
	if(axis == 'y')
	  corrMatHist.GetYaxis()->SetBinLabel(corrMatHistIndex,binLabel.c_str());
	corrMatHistIndex += 1;
      }
}

void write_bin_label(TH2D& corrMatHist, TH1* originSF1, TH1* originSF2, bool do_coarse){
  write_one_axis_bin_label(corrMatHist, originSF1, 'x', do_coarse);
  write_one_axis_bin_label(corrMatHist, originSF2, 'y', do_coarse);
}

void getCovarianceMatrix(std::vector<TString>uncList1, std::vector<TH1*>originSF_hvec1, std::vector<TString>uncList2, std::vector<TH1*>originSF_hvec2, TH2D& corrMatHist){
  int nx1 = originSF_hvec1.at(0)->GetNbinsX();
  int ny1 = originSF_hvec1.at(0)->GetNbinsY();
  int nz1 = originSF_hvec1.at(0)->GetNbinsZ();

  int nx2 = originSF_hvec2.at(0)->GetNbinsX();
  int ny2 = originSF_hvec2.at(0)->GetNbinsY();
  int nz2 = originSF_hvec2.at(0)->GetNbinsZ();

  // outer for loop
  for(unsigned int unc_i = 0; unc_i < uncList1.size(); unc_i++)
    for(unsigned int unc_j = 0; unc_j < uncList2.size(); unc_j++){
      if(uncList1[unc_i].CompareTo(uncList2[unc_j]) == 0){
	if(uncList1[unc_i].Contains("stat") ||
	   uncList1[unc_i].Contains("Stat") ||
	   uncList1[unc_i].Contains("STAT")){
	  std::cout<<"Stat uncertainty excluded from correlation: "
		   <<uncList1[unc_i].Data()<<std::endl;
	  continue;
	}
	int corrMatBinX = 1;
	for(int bin_nx1 = 1; bin_nx1 <= nx1; bin_nx1++)
	  for(int bin_ny1 = 1; bin_ny1 <= ny1; bin_ny1++)
	    for(int bin_nz1 = 1; bin_nz1 <= nz1; bin_nz1++)
	      {
		int corrMatBinY = 1;
		for(int bin_nx2 = 1; bin_nx2 <= nx2; bin_nx2++)
		  for(int bin_ny2 = 1; bin_ny2 <= ny2; bin_ny2++)
		    for(int bin_nz2 = 1; bin_nz2 <= nz2; bin_nz2++){
		      // Fetch uncertainty in original uncertainty hist
		      int bin1 = originSF_hvec1[unc_i]->
			GetBin(bin_nx1,bin_ny1,bin_nz1);
		      int bin2 = originSF_hvec2[unc_j]->
			GetBin(bin_nx2,bin_ny2,bin_nz2);
		      double unc1 = originSF_hvec1[unc_i]->GetBinContent(bin1);
		      double unc2 = originSF_hvec2[unc_j]->GetBinContent(bin2);
		      // add unc1+unc2 to the covariance matrix
		      int corrMatHistBin = corrMatHist.
			GetBin(corrMatBinX, corrMatBinY);
		      double pre = corrMatHist.GetBinContent(corrMatHistBin);
		      corrMatHist.SetBinContent(corrMatHistBin, pre+unc1*unc2);

		      // Update bin index
		      corrMatBinY += 1;
		      
		    }// End loop in nx2,ny2,nz2
		corrMatBinX += 1;
	      }// End loop in nx1,ny1,nz1
      }// End if uncList1[unc_i].CompareTo(uncList2[unc_j]) == 0
    }// End outer for loop
  return;
}

void getVariance( std::vector<TH1*>originSF_hvec1, std::vector<TH1*>originSF_hvec2,
		  std::vector<double> &variances1, std::vector<double> &variances2){
  int nx1 = originSF_hvec1.at(0)->GetNbinsX();
  int ny1 = originSF_hvec1.at(0)->GetNbinsY();
  int nz1 = originSF_hvec1.at(0)->GetNbinsZ();

  int nx2 = originSF_hvec2.at(0)->GetNbinsX();
  int ny2 = originSF_hvec2.at(0)->GetNbinsY();
  int nz2 = originSF_hvec2.at(0)->GetNbinsZ();

  // Calculating variance
  for(int bin_nx1 = 1; bin_nx1 <= nx1; bin_nx1++)
    for(int bin_ny1 = 1; bin_ny1 <= ny1; bin_ny1++)
      for(int bin_nz1 = 1; bin_nz1 <= nz1; bin_nz1++){
	double variance = 0;
	for (unsigned int i = 0; i < originSF_hvec1.size(); i++){
	  int bin1 = originSF_hvec1[i]->GetBin(bin_nx1,bin_ny1,bin_nz1);
	  double current_variance = originSF_hvec1[i]->GetBinContent(bin1);
	  variance += current_variance * current_variance;
	}
	variances1.push_back(variance);
      }

  for(int bin_nx2 = 1; bin_nx2 <= nx2; bin_nx2++)
    for(int bin_ny2 = 1; bin_ny2 <= ny2; bin_ny2++)
      for(int bin_nz2 = 1; bin_nz2 <= nz2; bin_nz2++){
	double variance = 0;
	for (unsigned int i = 0; i < originSF_hvec2.size(); i++){
	  int bin2 = originSF_hvec2[i]->GetBin(bin_nx2,bin_ny2,bin_nz2);
	  double current_variance = originSF_hvec2[i]->GetBinContent(bin2);
	  variance += current_variance * current_variance;
	}
	variances2.push_back(variance);
      }

  return;
}

void getCorrelationMatrix(std::vector<TString>uncList1, std::vector<TH1*>originSF_hvec1, std::vector<TString>uncList2, std::vector<TH1*>originSF_hvec2, TH2D& corrMatHist, bool do_coarse){

  int dim1 = originSF_hvec1.at(0)->GetDimension();
  int nx1 = originSF_hvec1.at(0)->GetNbinsX();
  int ny1 = originSF_hvec1.at(0)->GetNbinsY();
  int nz1 = originSF_hvec1.at(0)->GetNbinsZ();
  int nbins1 = nx1;
  if(dim1 > 1) nbins1 *= ny1;
  if(dim1 > 2) nbins1 *= nz1;

  int dim2 = originSF_hvec2.at(0)->GetDimension();
  int nx2 = originSF_hvec2.at(0)->GetNbinsX();
  int ny2 = originSF_hvec2.at(0)->GetNbinsY();
  int nz2 = originSF_hvec2.at(0)->GetNbinsZ();
  int nbins2 = nx2;
  if(dim2 > 1) nbins2 *= ny2;
  if(dim2 > 2) nbins2 *= nz2;

  write_bin_label(corrMatHist, originSF_hvec1[0], originSF_hvec2[0], do_coarse);
    
  getCovarianceMatrix(uncList1, originSF_hvec1, uncList2, originSF_hvec2, corrMatHist);

  std::vector<double> variances1;
  std::vector<double> variances2;
  // Note that the variance value stored starting from index 0 in the vector
  getVariance(originSF_hvec1, originSF_hvec2, variances1, variances2);

  //Calculate correlation matrix based on covariance matrix
  for(int i = 1; i <= nbins1; i++)
    for(int j = 1; j <= nbins2; j++){
      int bin = corrMatHist.GetBin(i,j);
      double corr = corrMatHist.GetBinContent(bin);
      if(abs(sqrt(variances1[i-1]*variances2[j-1])) < 1E-20){
	corr = 0;
      }
      else{
	corr = corr/sqrt(variances1[i-1]);
	corr = corr/sqrt(variances2[j-1]);
      }
      corrMatHist.SetBinContent(bin, corr);
    }  
  return;
}

int getTotalNbins(TH1* hist){
  int dim = hist->GetDimension();
  int nx = hist->GetNbinsX();
  int ny = hist->GetNbinsY();
  int nz = hist->GetNbinsZ();
  int nbins = nx;
  if(dim > 1) nbins *= ny;
  if(dim > 2) nbins *= nz;
  return nbins;
}

std::vector<TH1*>
coarseBinning(std::vector<TH1*> originSF_hvec, std::vector<Double_t> axis_vec){
  // Right now only support pt in y axis for (0,250)GeV or (0,600)GeV
  int nHist = originSF_hvec.size();
  int nbinsy = originSF_hvec[0]->GetNbinsY();
  int maxPt = originSF_hvec[0]->GetYaxis()->GetBinUpEdge(nbinsy);
  int minPt = originSF_hvec[0]->GetYaxis()->GetBinUpEdge(1);
  std::vector<TH1*> coarseSF_hvec;
   //249 is weird
  if(axis_vec[0] < minPt || axis_vec[axis_vec.size()-1] > maxPt+1){
    cout<<"--------------------------------------------------------------------"<<endl;
    cout<<"Error: Provided coarse binning pt range is out of bound."<<endl;
    cout<<"Printing original uncertianty pt range"<<endl;
    cout<<"maxPt: "<<maxPt<<", minPt: "<<minPt <<endl;
    cout<<"# of bins in y axis: "<<nbinsy<<endl;
    abort();
    //return coarseSF_hvec; // Return empty vector
  }
  // Set binning
  Double_t* axis;
  axis = new Double_t[axis_vec.size()];
  for(unsigned int i = 0; i < axis_vec.size(); i++){
    axis[i] = axis_vec[i];
  }

  // Apply coarse binning to original histograms
  for(unsigned int unc_i = 0; unc_i < originSF_hvec.size(); unc_i++){
    TH1* tempHist = (TH1*)originSF_hvec[unc_i]->Clone();
    tempHist->Reset();
    tempHist->GetYaxis()->Set(axis_vec.size()-1,axis);
    for(unsigned int coarseYbin = 1; coarseYbin <= axis_vec.size()-1; coarseYbin++){
      int tempHistBin = tempHist->GetBin(1,coarseYbin,1);
      Double_t coarseYbinCenter = (axis[coarseYbin]+axis[coarseYbin-1])/2;
      int originYbin = originSF_hvec[unc_i]->GetYaxis()->FindBin(coarseYbinCenter);
      int originBin = originSF_hvec[unc_i]->GetBin(1,originYbin,1);
      double coarseBinContent = originSF_hvec[unc_i]->GetBinContent(originBin);
      tempHist->SetBinContent(tempHistBin, coarseBinContent);
      if(coarseYbin == 1){
	double low = originSF_hvec[unc_i]->GetYaxis()->GetBinLowEdge(originYbin);
	double up = originSF_hvec[unc_i]->GetYaxis()->GetBinUpEdge(originYbin);
	//cout<<coarseYbinCenter<<" "<<originYbin<<" "<<coarseYbin<<" "<<coarseBinContent<<" "<<maxPt<<" "<<low<<" "<<up<<endl;
      }
    }
    coarseSF_hvec.push_back(tempHist);
  }

  return coarseSF_hvec;
}

void createEnvFile(std::string cdiFileName, std::string envFileName){
  std::ofstream fout(envFileName.c_str());
  fout << "File: " << cdiFileName <<endl;
  fout.close();
  return;
}

void getCorrelation(std::string cdiFileName1, std::string jetAuthor1, std::string TaggerToUse1,
		     std::string OperationPoint1, std::string label1,
		     std::string cdiFileName2, std::string jetAuthor2, std::string TaggerToUse2,
		     std::string OperationPoint2, std::string label2,
		     bool do_coarse = false,
		     std::vector<Double_t> axis_vec1 = {}, std::vector<Double_t> axis_vec2 = {})
{

  gStyle -> SetPalette(1); 

  if (do_coarse == true && (axis_vec1.empty() || axis_vec2.empty())){
    std::cout<<"Error: Should provide axis bin vector if you choose to do coarse"<<std::endl;
    abort();
  }

  // Preperation for initializing CalibrationInterfaceRoot. (create .env file.)
  std::string envFileName1 = "getCorrelation_cdi1.env";
  std::string envFileName2 = "getCorrelation_cdi2.env";
  createEnvFile(cdiFileName1, envFileName1);
  createEnvFile(cdiFileName2, envFileName2);  

  // Fetch original uncertainties
  std::vector<TH1*> originSF_hvec1;
  std::vector<TString> uncList1;
  fetchUncertainties(envFileName1, jetAuthor1, TaggerToUse1, OperationPoint1, label1, originSF_hvec1, uncList1);

  std::vector<TH1*> originSF_hvec2;
  std::vector<TString> uncList2;
  fetchUncertainties(envFileName2, jetAuthor2, TaggerToUse2, OperationPoint2, label2, originSF_hvec2, uncList2);  

  // Do coarse binning for fixed cut working point if needed:
  if(do_coarse){
    originSF_hvec1 = coarseBinning(originSF_hvec1, axis_vec1);
    originSF_hvec2 = coarseBinning(originSF_hvec2, axis_vec2);
  }
  
  int nbins1 = getTotalNbins(originSF_hvec1[0]);
  int nbins2 = getTotalNbins(originSF_hvec2[0]);

  // Get matrix title
  std::string common_setup = "";
  std::string xaxis = "";
  std::string yaxis = "";
  if(jetAuthor1.compare(jetAuthor2) == 0){
    common_setup += jetAuthor1+"/";
  }else{
    xaxis += jetAuthor1+"/";
    yaxis += jetAuthor2+"/";
  }
  if(TaggerToUse1.compare(TaggerToUse2) == 0){
    common_setup += TaggerToUse1+"/";
  }else{
    xaxis += TaggerToUse1+"/";
    yaxis += TaggerToUse2+"/";
  }
  if(OperationPoint1.compare(OperationPoint2) == 0){
    common_setup += OperationPoint1+"/";
  }else{
    xaxis += OperationPoint1+"/";
    yaxis += OperationPoint2+"/";
  }
  if(label1.compare(label2) == 0){
    common_setup += label1+"/";
  }else{
    xaxis += label1+"/";
    yaxis += label2+"/";
  }
  if(common_setup.back() == '/') common_setup = common_setup.substr(0, common_setup.size()-1);
  if(xaxis.back() == '/') xaxis = xaxis.substr(0, xaxis.size()-1);
  if(yaxis.back() == '/') yaxis = yaxis.substr(0, yaxis.size()-1);
  std::string matName = yaxis+" vs. "+xaxis+" ("+common_setup+")";
  std::replace(common_setup.begin(), common_setup.end(), '/', '_');
  std::replace(xaxis.begin(), xaxis.end(), '/', '_');
  std::replace(yaxis.begin(), yaxis.end(), '/', '_');
  std::string plotName = yaxis+"_vs_"+xaxis+"_"+common_setup; 
  // Get matrix title end
 
  TH2D corrMatHist("CorrelationMatrix", matName.c_str(), 
		   nbins1, 0, nbins1,
		   nbins2, 0, nbins2);
  getCorrelationMatrix(uncList1, originSF_hvec1, uncList2, originSF_hvec2, corrMatHist, do_coarse);
  
  TCanvas *c = new TCanvas("c1","c1", 800, 800);
  corrMatHist.SetStats(0);
  corrMatHist.GetXaxis()->SetLabelSize(0.02);
  corrMatHist.GetYaxis()->SetLabelSize(0.02);
  corrMatHist.GetZaxis()->SetLabelSize(0.02);

  corrMatHist.GetYaxis()->SetLabelOffset(0);
  corrMatHist.GetXaxis()->SetTitleOffset(1.7);
  if (do_coarse)
    corrMatHist.GetYaxis()->SetTitleOffset(2.5);
  else
    corrMatHist.GetYaxis()->SetTitleOffset(1.7);
  corrMatHist.GetXaxis()->SetTitleSize(0.02);
  corrMatHist.GetYaxis()->SetTitleSize(0.02);
  
  if(OperationPoint2.find("FixedCut") !=std::string::npos){
    corrMatHist.GetXaxis()->SetTitle((xaxis+"      pt(GeV)").c_str());
    corrMatHist.GetYaxis()->SetTitle((yaxis+"      pt(GeV)").c_str());
  }else{
    corrMatHist.GetXaxis()->SetTitle(xaxis.c_str());
    corrMatHist.GetYaxis()->SetTitle(yaxis.c_str());
  }
  corrMatHist.Draw("colz");
    // Here assumming OperationPoint1 == OperationPoint2
  // Here assumming TaggerToUse1 == TaggerToUse2
  std::string output_path = "../plots/";
  mkdir(output_path.c_str(), S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);
  output_path += "correlation_matrix/";
  mkdir(output_path.c_str(), S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);
  output_path += yaxis+"_vs_"+xaxis+"_"+TaggerToUse1+"_"+OperationPoint1+"/";
  mkdir(output_path.c_str(), S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);
  c->SaveAs((output_path + plotName+".png").c_str());
}

void getAllCorrelation(std::string cdiFileName1, std::string jetAuthor1, std::string TaggerToUse1,
			std::string cdiFileName2, std::string jetAuthor2, std::string TaggerToUse2)
{
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_60", "B",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_60", "B");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_60", "C",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_60", "C");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_60", "T",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_60", "T");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_60", "Light",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_60", "Light");

  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_70", "B",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_70", "B");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_70", "C",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_70", "C");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_70", "T",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_70", "T");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_70", "Light",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_70", "Light");

  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_77", "B",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_77", "B");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_77", "C",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_77", "C");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_77", "T",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_77", "T");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_77", "Light",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_77", "Light");

  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_85", "B",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_85", "B");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_85", "C",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_85", "C");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_85", "T",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_85", "T");
  getCorrelation(cdiFileName1, jetAuthor1, TaggerToUse1, "FixedCutBEff_85", "Light",
		  cdiFileName2,jetAuthor2, TaggerToUse2, "FixedCutBEff_85", "Light");

}
