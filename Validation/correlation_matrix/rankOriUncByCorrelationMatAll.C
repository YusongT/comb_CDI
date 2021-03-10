// To do: Recheck the assignment of histSF and histEigen. 
// This code assuming fixed cut WP only depends on pt
/*
  Copyright (C) 2002-2017 CERN for the benefit of the ATLAS collaboration
*/

/*
  Author:  Yan Ke
  Purpose: Show the nth largest uncertainty contribute to correlation matrix
                 produced by findCorrelation.C
  Created: Created: Tue Dec 15 18:02:57 CET 2020
  Usage:

    root -l 
    [] gSystem -> Load("libCalibrationDataInterface.so");
    [] gROOT->ProcessLine(".L rankOriUncByCorrelationMat.C");
    [] rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
                                                         OperationPoint1, label1,
		                                         cdiFileName2, jetAuthor2, TaggerToUse2,
							 OperationPoint2, label2, nthLargest)

    Example input parameter:
    cdiFileName1 = "2017-21-13TeV-MC16-CDI-2019-07-30_v1_CustomMaps_bugfree.root";
    jetAuthor1 = "AntiKt4EMTopoJets";
    TaggerToUse1 = "MV2c10";
    OperationPoint1 = "FixedCutBEff_70";
    label1 = "B"
    cdiFileName2 = "2017-21-13TeV-MC16-CDI-2019-07-30_v1_CustomMaps_bugfree.root";
    jetAuthor2 = "AntiKtVR30Rmax4Rmin02TrackJets";
    TaggerToUse2 = "MV2c10";
    OperationPoint2 = "FixedCutBEff_70";
    label2 = "B"
    nthLargest = 1

    This will give the correlation matrix of by the 1st largest uncertainty
    contributing to the correlation matrix between two flavour tagging setup.

    One can also produce the correlation matrix with coarsed bin setting by:
    [] rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
                                                         OperationPoint1, label1,
		                                         cdiFileName2, jetAuthor2, TaggerToUse2,
							 OperationPoint2, label2, nthLargest,
							 do_coarse, axis_vec1, axis_vec2)
    example:
    do_coarse = true
    axis_vec1 = {20,30,40,60,85,110,140,175,250,600} // coarsed binning edges that you interested in
    axis_vec2 = {10,20,30,60,100,250} // coarsed binning edges that you interested in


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

double findNthLargestElement(vector<double> v, int nthLargestElement) {
    // only two lines of code required.
    sort(v.begin(), v.end());
    return v[v.size() - nthLargestElement];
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

void write_bin_label(TH2D* corrMatHist, TH1* originSF1, TH1* originSF2, bool do_coarse){
  write_one_axis_bin_label(*corrMatHist, originSF1, 'x', do_coarse);
  write_one_axis_bin_label(*corrMatHist, originSF2, 'y', do_coarse);
}

void getCovarianceMatrix(std::vector<TString>uncList1, std::vector<TH1*>originSF_hvec1, std::vector<TString>uncList2, std::vector<TH1*>originSF_hvec2, std::vector<TH2D*>& individual_corr_hvec, std::vector<TString>& individual_corr_uncList, bool do_coarse = false){
  int nx1 = originSF_hvec1.at(0)->GetNbinsX();
  int ny1 = originSF_hvec1.at(0)->GetNbinsY();
  int nz1 = originSF_hvec1.at(0)->GetNbinsZ();

  int nx2 = originSF_hvec2.at(0)->GetNbinsX();
  int ny2 = originSF_hvec2.at(0)->GetNbinsY();
  int nz2 = originSF_hvec2.at(0)->GetNbinsZ();

  // outer for loop
  for(unsigned int unc_i = 0; unc_i < uncList1.size(); unc_i++)
    for(unsigned int unc_j = 0; unc_j < uncList2.size(); unc_j++){
      if(uncList1[unc_i].CompareTo(uncList2[unc_j]) == 0){ // stony brook default
	if(uncList1[unc_i].Contains("stat") ||
	   uncList1[unc_i].Contains("Stat") ||
	   uncList1[unc_i].Contains("STAT")){
	  std::cout<<"Uncertainty excluded from correlation: "
		   <<uncList1[unc_i].Data()<<std::endl;
	  continue;
	}
	//absolute binning label is not correct, but doesn't matter for single_corr_h
	TH2D* single_corr_h = new TH2D(uncList1[unc_i],uncList1[unc_i], 
				       getTotalNbins(originSF_hvec1[0]), 0, getTotalNbins(originSF_hvec1[0]),
				       getTotalNbins(originSF_hvec2[0]), 0, getTotalNbins(originSF_hvec2[0]));
	write_bin_label(single_corr_h, originSF_hvec1[0], originSF_hvec2[0], do_coarse);
	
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
		      int Bin = single_corr_h->GetBin(corrMatBinX, corrMatBinY);
		      single_corr_h->SetBinContent(Bin, unc1*unc2);
		      // stony brook debug begin
		      //if(corrMatBinX == 1 && individual_corr_hvec.size() == 21){
		      //std::cout<<"unc1: "<<unc1<<std::endl;
		      //std::cout<<"unc2"<<unc2<<std::endl;
		      //}
		      //stony brook debug end

		      // Update bin index
		      corrMatBinY += 1;
		      
		    }// End loop in nx2,ny2,nz2
		corrMatBinX += 1;
	      }// End loop in nx1,ny1,nz1
	individual_corr_hvec.push_back(single_corr_h);
	individual_corr_uncList.push_back(uncList1[unc_i]);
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

TH2D* getCorrelationMatrix(std::vector<TString>uncList1, std::vector<TH1*>originSF_hvec1, std::vector<TString>uncList2, std::vector<TH1*>originSF_hvec2, int nthLargest, TString& nthLargestUncName, bool do_coarse){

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

  std::vector<TH2D*> individual_corr_hvec;
  std::vector<TString> individual_corr_uncList;
  getCovarianceMatrix(uncList1, originSF_hvec1, uncList2, originSF_hvec2, 
		      individual_corr_hvec, individual_corr_uncList, do_coarse);

  std::vector<double> variances1;
  std::vector<double> variances2;
  // Note that the variance value stored starting from index 0 in the vector
  getVariance(originSF_hvec1, originSF_hvec2, variances1, variances2);

  std::vector<double> correlation_sum_vec;

  for(unsigned int unc_i = 0; unc_i < individual_corr_hvec.size(); unc_i++){
    double individual_correlation_sum = 0;
    for(int i = 1; i <= nbins1; i++)
      for(int j = 1; j <= nbins2; j++){
	int bin = individual_corr_hvec[unc_i]->GetBin(i,j);
	double corr = individual_corr_hvec[unc_i]->GetBinContent(bin);
	if(abs(sqrt(variances1[i-1]*variances2[j-1])) < 1E-20){
	  corr = 0;
	}
	else{
	  corr = corr/sqrt(variances1[i-1]);
	  corr = corr/sqrt(variances2[j-1]);
	}
	if (abs(corr) < 1E-20){corr = 1E-20;} // To prevent drawing white on canvas.
	individual_corr_hvec[unc_i]->SetBinContent(bin, corr);
	individual_correlation_sum += fabs(corr);
      }
    correlation_sum_vec.push_back(individual_correlation_sum);
  }

  TH2D* dummy;
  double nthLargestVal = findNthLargestElement(correlation_sum_vec, nthLargest);
  for(unsigned int i = 0; i < correlation_sum_vec.size(); i++){
    if (nthLargestVal == correlation_sum_vec[i]){
      cout<<"The "<<nthLargest<<"th largest uncertainty is: "
	  <<individual_corr_hvec[i]->GetTitle()<<endl;
      //TCanvas *c = new TCanvas("c1","c1", 800, 800);
      individual_corr_hvec[i]->SetStats(0);
      individual_corr_hvec[i]->GetXaxis()->SetLabelSize(0.02);
      individual_corr_hvec[i]->GetYaxis()->SetLabelSize(0.02);
      individual_corr_hvec[i]->GetZaxis()->SetLabelSize(0.015);
      nthLargestUncName = individual_corr_uncList[i];
      return individual_corr_hvec[i];
      break;
    }
  }

  return dummy;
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


TH1D* getUncertaintyHist(TString uncName, std::vector<TString> uncList, std::vector<TH1*>hunc_vec){
  TH1D* dummy;
  for (unsigned int i = 0; i < uncList.size(); i++){
    if(uncName.CompareTo(uncList[i]) == 0){
      TH1* hunc = (TH1*)hunc_vec[i]->Clone();
      unsigned int ny = hunc->GetNbinsY();
      std::string oneunc_name = std::string(uncName.Data());
      // Copy the histogram from th1 to th1d
      TH1D *h_oneunc = new TH1D(oneunc_name.c_str(), oneunc_name.c_str(),
				ny,hunc->GetYaxis()->GetBinLowEdge(1),
				hunc->GetYaxis()->GetBinUpEdge(ny));
      hunc->GetYaxis()->Copy(*dynamic_cast<TObject*>(h_oneunc->GetXaxis()));
      for(int biny = 1; biny <= ny; biny++){
	int b = hunc->GetBin(1, biny,1);
	double up = hunc->GetYaxis()->GetBinUpEdge(biny);
	double low = hunc->GetYaxis()->GetBinLowEdge(biny);
	double up_one = h_oneunc->GetXaxis()->GetBinUpEdge(biny);
	double low_one = h_oneunc->GetXaxis()->GetBinLowEdge(biny);	  
	h_oneunc->SetBinContent(biny, hunc->GetBinContent(b));
      }
      
      h_oneunc->SetStats(0);
      h_oneunc->GetYaxis()->SetTitle("uncertainty");
      h_oneunc->GetXaxis()->SetTitle("pT(GeV)");
      h_oneunc->GetYaxis()->SetTitleOffset(1.4);
      h_oneunc->GetXaxis()->SetLabelSize(0.02);
      h_oneunc->GetYaxis()->SetLabelSize(0.02);
      return h_oneunc;
    }
  }
  return dummy;
}

void rankOriUncByCorrelationMat(
		     std::string cdiFileName1, std::string jetAuthor1, std::string TaggerToUse1,
		     std::string OperationPoint1, std::string label1,
		     std::string cdiFileName2, std::string jetAuthor2, std::string TaggerToUse2,
		     std::string OperationPoint2, std::string label2,
		     int nthLargest,
		     bool do_coarse = false,
		     std::vector<Double_t> axis_vec1 = {}, std::vector<Double_t> axis_vec2 = {})
{

  gStyle -> SetPalette(1); 

  // Preperation for initializing CalibrationInterfaceRoot. (create .env file.) 
  std::string envFileName1 = "findCorrelation_cdi1.env";
  std::string envFileName2 = "findCorrelation_cdi2.env";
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
  std::replace(common_setup.begin(), common_setup.end(), '/', '_');
  std::string plotName = yaxis+"_vs_"+xaxis+"_"+common_setup+"_corrTop"+std::to_string(nthLargest);
  
  TString nthLargestUncName;
  TH2D* outhist = getCorrelationMatrix(uncList1, originSF_hvec1, uncList2, originSF_hvec2, nthLargest, nthLargestUncName, do_coarse);
  
  TCanvas *c = new TCanvas("c1","c1", 800, 800);
  outhist->SetStats(0);
  outhist->GetXaxis()->SetLabelSize(0.02);
  outhist->GetYaxis()->SetLabelSize(0.02);
  outhist->GetZaxis()->SetLabelSize(0.015);

  outhist->GetYaxis()->SetLabelOffset(0);
  outhist->GetXaxis()->SetTitleOffset(1.7);
  if (do_coarse)
    outhist->GetYaxis()->SetTitleOffset(2.5);
  else
    outhist->GetYaxis()->SetTitleOffset(1.7);
  outhist->GetXaxis()->SetTitleSize(0.02);
  outhist->GetYaxis()->SetTitleSize(0.02);
  
  std::string matname = "";
  matname += outhist->GetTitle();
  outhist->SetTitle((matname + " contribution" + " (" + common_setup + ")").c_str());
  if(OperationPoint2.find("FixedCut") !=std::string::npos){
    outhist->GetXaxis()->SetTitle((xaxis+"      pt(GeV)").c_str());
    outhist->GetYaxis()->SetTitle((yaxis+"      pt(GeV)").c_str());
  }else{
    outhist->GetXaxis()->SetTitle(xaxis.c_str());
    outhist->GetYaxis()->SetTitle(yaxis.c_str());
  }

  outhist->Draw("colz");
  // Here assumming OperationPoint1 == OperationPoint2
  // Here assumming TaggerToUse1 == TaggerToUse2
  std::string output_path = "../plots/";
  mkdir(output_path.c_str(), S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);
  output_path += "correlation_matrix/";
  mkdir(output_path.c_str(), S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);
  output_path += yaxis+"_vs_"+xaxis+"_"+TaggerToUse1+"_"+OperationPoint1+"/";
  mkdir(output_path.c_str(), S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);
  c->SaveAs((output_path + plotName + ".png").c_str());
  c->Close();

  // ---------------------------------------------
  // Now start producing uncertainty vs. pt plot
  TH1D* oneUncHist1 = getUncertaintyHist(nthLargestUncName, uncList1, originSF_hvec1);
  TH1D* oneUncHist2 = getUncertaintyHist(nthLargestUncName, uncList2, originSF_hvec2);

  std::string oneUncName = std::string(nthLargestUncName.Data());
  c = new TCanvas("oneunc", "oneunc", 800, 800);
  double hmax = std::max(oneUncHist1->GetMaximum(), oneUncHist2->GetMaximum());
  double hmin = std::min(oneUncHist1->GetMinimum(), oneUncHist2->GetMinimum());
  if (hmax < 0) hmax = 0.05;
  if (hmin < 0) hmin = hmin*1.2; else hmin = 0;
  std::replace(common_setup.begin(), common_setup.end(),'/','-');
  oneUncHist1->GetYaxis()->SetRangeUser(hmin, hmax*1.5);
  oneUncHist2->GetYaxis()->SetRangeUser(hmin, hmax*1.5);
  oneUncHist1->SetTitle((common_setup+" "+oneUncName+" vs. pt").c_str());
  oneUncHist2->SetTitle((common_setup+" "+oneUncName+" vs. pt").c_str());
  oneUncHist1->SetLineColor(kBlack);
  oneUncHist2->SetLineColor(kRed);

  // Draw the histogram which has the largest max pt value first. 
  // Otherwise the the max pt value of this histogram might not be visible because
  // we sued draw("hist same").
  // Right now ignore lower bin since there are not much difference in lower pt bins between settings. This need to be imporved later.
  if (oneUncHist1->GetXaxis()->GetBinUpEdge(oneUncHist1->GetNbinsX()) > 
      oneUncHist2->GetXaxis()->GetBinUpEdge(oneUncHist2->GetNbinsX())){
    oneUncHist1->Draw("hist");
    oneUncHist2->Draw("hist same");
  }
  else{
    oneUncHist2->Draw("hist");
    oneUncHist1->Draw("hist same");
  }
  // Finished dealing with different axis.
  TLegend *L = new TLegend(0.194, 0.779, 0.886, 0.911);
  L->SetFillColor(0);
  L->SetLineWidth(0);
  L->SetTextSize(0.025);
  L->SetBorderSize(1);
  L->SetLineColor(kWhite);
  L->AddEntry(oneUncHist1, xaxis.c_str(), "lep"); 
  L->AddEntry(oneUncHist2, yaxis.c_str(),"lep"); 
  L->Draw();
  c->SaveAs((output_path + common_setup + "_" + oneUncName + "_vs_pt.png").c_str());
  c->Close();
}

void rankOriUncByCorrelationMatAll(
		    std::string cdiFileName1, std::string jetAuthor1, std::string TaggerToUse1,
		    std::string cdiFileName2, std::string jetAuthor2, std::string TaggerToUse2){
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_60", "B",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_60", "B", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_60", "C",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_60", "C", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_60", "T",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_60", "T", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_60", "Light",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_60", "Light", 1);

  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_70", "B",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_70", "B", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_70", "C",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_70", "C", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_70", "T",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_70", "T", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_70", "Light",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_70", "Light", 1);

  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_77", "B",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_77", "B", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_77", "C",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_77", "C", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_77", "T",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_77", "T", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_77", "Light",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_77", "Light", 1);

  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_85", "B",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_85", "B", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_85", "C",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_85", "C", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_85", "T",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_85", "T", 1);
  rankOriUncByCorrelationMat(cdiFileName1, jetAuthor1, TaggerToUse1,
			     "FixedCutBEff_85", "Light",
			     cdiFileName2, jetAuthor2, TaggerToUse2,
			     "FixedCutBEff_85", "Light", 1);

}
