/*!
  \file continuousTandP.cpp
  \brief Perform the pseudo-continuous calibration from inclusive calibration at various WP
*/

#include <string>
#include <cstring>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <map>
#include <cmath>
#include <cstdarg> // var args

#include <TROOT.h>
#include <TSystem.h>
#include <TNamed.h>
#include <TApplication.h>
#include <TStyle.h>
#include <TFile.h>
#include <TCanvas.h>
#include <TLegend.h>
#include <TString.h>
#include <TLatex.h>

#include <TH1.h>
#include <TH2F.h>
#include <TH3F.h>
#include <TMath.h>
#include <TVectorD.h>
#include <TMatrixD.h>
#include <TMatrixDSym.h>
#include <TMatrixDSymEigen.h>

#include "operatingpoint.h"
#include "operatingpoint3D.h" //new ---> for 3D inputs
#include "workingpointefficiencies.h" //new ---> for 3D inputs
#include "readfile.h"
#include "readfile_3D.h" //new ---> for 3D inputs
#include "readWP.h" //new ---> for 3D inputs
#include "computecomp.h"
#include "syst.h"
#include "binstat.h"
#include "reduction.h"
#include "MV2cBins.h"


#ifndef XXX
#define XXX std::cout<< "I am here : " << __FILE__ << "::L" << __LINE__ << std::endl;
#endif

bool verbose = false;
bool verbose_final = true;
bool drawPlots = false;
bool verbose_debug = false; 

stringstream sfilePath;
float alpha = 0.9; // fill color transparency

using namespace std;

TApplication app("app",0,NULL);

double Vii(binstat bin, double sumVkk, double vscale_i);
double Vij(binstat bin_i, binstat bin_j, double sumVkk, double vscale_i, double vscale_j = 1);
vector<double> getBins(vector<string> sbins);
void setHists(TH3F *h);
void printCanvas(TCanvas *c, string filename);


/*!
  \brief Main code performing the continuous calibration
  \param argv List of text files
*/

int main(int argc, char* argv[]){
   
  gROOT->SetBatch(kTRUE);
  gErrorIgnoreLevel = kWarning;

  //std::cout.precision(3);

  setMV2cBins();

  bool applyReduction = false;
  bool lremove_extra = false;
  map<int, bool> lremove_extra_3D;

  int flav = -1;
  string flavour;
  string tagger;
  string jetcoll;
  vector <op> ops; // operating points information from the cumulative calibration
  op_3D op3D; // operating points information from continuous calibration
  WP tmpWP;
  vector<double> tagweight; // operating points' tag weight values
  ops.clear(); //

  // ----------------------------------------------------------------------
  // read input files, get operating points and calibration files
  // if user analysis efficiencies are given in a root file in addition
  // to the calibration analysis SF in the txt file, retrieve all numbers
  // ----------------------------------------------------------------------
  string input(argv[1],strlen(argv[1]));
  string rootfile = "";
  bool Is3D = false; //---> useless if operatingpoint3D.h is not included

  for (int i=1; i<argc; i++) {
    string sfile(argv[i],strlen(argv[i]));
    ifstream ifile(sfile.c_str());
    
    if(ifile.is_open()){ //---debug
      cout << "file " << argv[i] << " is open" << endl; //---debug
      cout << "reading the " << i << "e file" << endl;} //---debug
    else cout << "error opening file" <<endl; //---debug
    // retrieve the file's configuration
    string str; getline(ifile,str);
    if (str.length() < 1)
      {
	cout << "Make sure the first line of your inputs file is not empty" << endl;
      }
    vector<string> sub = substrings(str,"(",",",")");
    string tagw;
    
    flavour = sub[1];
    tagger  = sub[2];
    tagw    = sub[3];// tag weight in run 1, efficiency point in run 2 --> useless with 3D (continuous) inputs
    jetcoll = sub[4];
    //if (tagger.find("MV2c10")!=string::npos or tagger.find("MV2r")!=string::npos) 
    if (tagger.find("MV2")!=string::npos) 
      tagweight.push_back(-1.);
    else if (tagger.find("DL1")!=string::npos)
      tagweight.push_back(-20.);
    else 
      cout << tagger << " is unknown \nknown taggers are: DL1 and MV2c10" << endl;
    if (tagw == "Continuous" || tagw == "continuous"){ //---> only if operatingpoint3D.h is included
      Is3D = true;
      //tagweight.pop_back(); //---> to get rid off the first -1 which is unnecessary in case of 3D inputs as all efficiency bins are given (especially eff=100 so -1 is read in MV2cBins.h!)
    } /////////////
    
    map<string,map<int,double> > effmap;
    if (TString(jetcoll).Contains("TrackJets")) {
      effmap = effmapTrack; //!not to be used outdated
    }
    else {
      effmap = effmapTopo; //! not to be used in 3D input case because the bin edge should be read directly from the input 
    }
    
    //if(verbose)
    cout << sfile << " ---> " << "Processing  " << jetcoll << "  " << flavour << "  " << tagger << "  " << tagw << endl;
    cout << "the " << i << "th file out of " << argc << endl; //---debug
    
    // run 2 naming : the efficiency cut is written instead of the wp weight 
    if(tagw.find("_") != string::npos) {
      int eff = atof(tagw.substr(tagw.find("_")+1).c_str());
      tagweight.push_back(effmap[tagger][eff]);
    }
    else if (Is3D){ //TimTim's feature : 3D OP only
      //XXX; //---debug
      readWP(sfile.c_str(), tmpWP);
      for(int i=0; i<tmpWP.vcut.size(); i++){
	cout << tmpWP.eff[i+1] << " => " << tmpWP.vcut[i] << endl; //---debug
	tagweight.push_back(tmpWP.vcut[i]); 
	//tagweight.push_back(effmap[tagger][tmpWP.eff[i]]);
	cout << tagweight[tagweight.size()-1] << endl; //---debug
      }       
      if (verbose_debug){ //---debug
	XXX;
	cout << "#Efficiencies: " << tmpWP.eff.size() << endl;
	cout << "Efficiency values: " << endl;
	for(int i=0; i<tmpWP.eff.size(); i++)
	  cout << tmpWP.eff[i] << endl;
      }
      
    } /////////////
    
    else {
      tagweight.push_back(atof(tagw.c_str()));
    }
    
    //---------------- initialisation of a continuous OP and and generation of ops based on each efficiency it contains
    op_3D tmp3D;
    readfile3D(sfile.c_str(),tmp3D);
    //      op3D=tmp3D;
    //XXX; //---debug
    
    readfile3D(sfile.c_str(),op3D);
    //XXX; //---debug
    if(verbose_debug){
      cout << "Efficiencies stored in op3D: " << endl; //---debug 
      for(int i=0; i<op3D.eff.size(); i++){ //---debug
	cout << op3D.eff[i] << endl;
      }
    }
    XXX; //---debug
    cout << "i: " << i << endl; //---debug
    for (int i=0; i<tmp3D.eff.size(); i++){
      
      if((int)(tmp3D.extratio.find(tmp3D.eff[i])->second).size() > 0){
	lremove_extra_3D[tmp3D.eff[i]] = true;
      }
      else {
	lremove_extra_3D[tmp3D.eff[i]] = false;
      }
      
      op tmp;
      tmp.pt = tmp3D.pt.find(tmp3D.eff[i])->second;
      tmp.eta = tmp3D.eta.find(tmp3D.eff[i])->second;
      //tmp.ntag = tmp3D.ntag.find(tmp3D.eff[i])->second;
      //tmp.n = tmp3D.n.find(tmp3D.eff[i])->second;
      //tmp.effMC = tmp3D.effMC.find(tmp3D.eff[i])->second;
      //tmp.sig_ntag = tmp3D.sig_ntag.find(tmp3D.eff[i])->second;
      //tmp.sig_n = tmp3D.sig_n.find(tmp3D.eff[i])->second;
      tmp.sf = tmp3D.sf.find(tmp3D.eff[i])->second;
      tmp.sf_sys = tmp3D.sf_sys.find(tmp3D.eff[i])->second;
      //if (tmp3D.sf_stat.find(tmp3D.eff[i])!=string::npos)
      tmp.sf_stat = tmp3D.sf_stat.find(tmp3D.eff[i])->second; //when stat. unc. are given with the central value
      //cout << "tmp3D.sf_stat.find(tmp3D.eff[i])->second: " << tmp3D.sf_stat.find(tmp3D.eff[i])->second.back() << endl; //---debug
      cout << "bin: " << i << endl; //---debug
      for (int ii = 0; ii < tmp.sf_stat.size(); ii++)
	cout << "tmp.sf_stat[" << ii << "]: " << tmp.sf_stat[ii] << endl; //---debug
      //displayOP3D(tmp3D,"sf_stat"); //---debug
      //cout << "stat.: " << tmp.sf_stat <<endl; //---debug
      //cout << "usys: " << tmp3D.sf_usys.size() << endl; //---debug
      if (tmp3D.sf_usys.size()) 
	tmp.sf_usys = tmp3D.sf_usys.find(tmp3D.eff[i])->second;
      //tmp.extfact = tmp3D.extfact.find(tmp3D.eff[i])->second;
      //tmp.extratio = tmp3D.extratio.find(tmp3D.eff[i])->second;
      ops.push_back(tmp);
    }
    
    //XXX; //---debug
    if (flavour == "light") flav = 0;
    if (flavour == "charm") flav = 4;
    if (flavour == "beauty" ||
	flavour == "bottom" ) flav = 5;
    if (flavour == "tau") flav = 15;
    
    if (flav < 0) {
      cout << "Exiting : no valid flavour retrieved" << endl;
      exit(1);
    }
    if (tagger.find("MV2")!=string::npos)
      tagweight.push_back(1);
    else if (tagger.find("DL1")!=string::npos)
      tagweight.push_back(20.);
    cout << tagger << endl; //---debug
    for (int i = 0; i<tagweight.size(); i++)
      cout << "tagweight.at(" << i << "): " << tagweight.at(i) << endl; //---debug
  } //---------------------------- end of reading files ----------------------------//
  
  //XXX; //---debug
  
  TString config;
  config += tagger;
  config += "_";
  config += jetcoll;

  vector<double> pTbins  = getBins(ops[0].pt);
  vector<double> etabins = getBins(ops[0].eta);
  const int npTbins  = pTbins.size()-1; // here -1 is needed because pTbins contains the boundaries of the bins
  const int netabins = etabins.size()-1; // here -1 is needed because etabins contains the boundaries of the bins
  const int ntbins = op3D.eff.size(); // tagweight bins
  //  int ntbins   = ops.size() + 1;// tagweight bins, const int ntbins
  //  if(Is3D){
  //    ntbins = ops.size(); //all the tagweight bins are given in the 3D input !!
  //    //npTbins = pTbins.size(); // here -1 is needed because pTbins contains the boundaries of the bins
  //    //netabins = etabins.size(); //
  //  }
  cout << "#tagweight bins: " << ntbins <<endl; //---debug
  const int nkbins   = npTbins*netabins;// kinematic bins

  if (ntbins != argc && !Is3D) { // !Is3D is needed in a case of 3D input a single file can provide all the tagweight bins
    cout << "Number of OPs doesn't match" << endl;
    exit(1);
  }

  // print some informations about the calibration under process
  cout << "-------------------------------------------------" << endl;
  // general informations
  cout << flavour;
  if (jetcoll.find("EM") != string::npos)
    cout << " --> EM Jets ";
  else if (jetcoll.find("VR") != string::npos)
    cout << " --> VR Jets ";
  else if (jetcoll.find("PFlow") != string::npos)
    cout << " --> PFlow Jets ";
  else
    cout << " --> LC Jets ";
  cout << " --> " << tagger;
  cout << endl;
  // operating points / tag weight bin boundaries
  cout << "Tagweight :  ";
  for (int i=0; i<(int)tagweight.size(); i++)
    cout << tagweight[i] << "  ";
  cout << endl;
  // kinematic bins
  cout << "[pT]";  for (int ipt=0; ipt<npTbins; ipt++)  {cout << "[" << pTbins[ipt]  << ";" << pTbins[ipt+1]  << "]";} cout << endl;
  cout << "[eta]"; for (int ieta=0; ieta<netabins; ieta++) {cout << "[" << etabins[ieta] << ";" << etabins[ieta+1] << "]";} cout << endl;
  cout << "-------------------------------------------------" << endl;

  // --------------------------------------------------------------------
  // read the user analysis efficiencies contained in the input root file
  // --------------------------------------------------------------------
  vector<vector<double> > xtrue_eff; xtrue_eff.resize(nkbins); 
  for (int kbin=0; kbin<nkbins; kbin++)
    { 
      xtrue_eff[kbin].resize(ntbins,0);
    }

  // -------------------------------------------------------
  // declare and intialize all needed vectors and histograms
  // -------------------------------------------------------
  // covariance matrix
  TMatrixDSym cov_stat(npTbins*netabins*ntbins); // to be written in the output root file
  //TMatrixDSym cov_tot(npTbins*netabins*ntbins);
  // eventually used for eigen vector decomposition
  TMatrixD cov(npTbins*netabins*ntbins,npTbins*netabins*ntbins); // used for reduction

  // scale factors
  if(verbose_debug){
    XXX; //---debug
    cout << "tagweight: " << endl; //---debug 
    for (int i=0; i<tagweight.size(); i++){ //---debug
      cout << tagweight[i] << endl;
    }
    cout << "pTbins: " << endl; //---debug
    for (int i=0; i<pTbins.size(); i++){ //---debug
      cout << pTbins[i] << endl;
    }
    cout << "etabins: " << endl; //---debug
    for (int i=0; i<etabins.size(); i++){ //---debug
      cout << etabins[i] << endl;
    }
  }

  TH3F *th2_sf = new TH3F("SF", "SF", npTbins, &pTbins[0], netabins, &etabins[0], ntbins, &tagweight[0]);
  setHists(th2_sf);
  TH3F* th2_sf_withSyst = new TH3F("SF_syst", "SF_syst", npTbins, &pTbins[0], netabins, &etabins[0], ntbins, &tagweight[0]);
  setHists(th2_sf_withSyst);

  // systematics
  //XXX; //---debug
  TH2F hsyst("hsyst","hsyst",ntbins*npTbins*netabins,0,ntbins*npTbins*netabins,ntbins*npTbins*netabins,0,ntbins*npTbins*netabins);
  map<string, double>::iterator it;
  map<string,TH3F*> mth2_sys;
  map<string,TH3F*> mth2_usys;
  mth2_sys["MCreference"] = new TH3F("MCreference", "MCreference", npTbins, &pTbins[0], netabins, &etabins[0], ntbins, &tagweight[0]);
  mth2_sys["systematics"] = new TH3F("systematics", "systematics", npTbins, &pTbins[0], netabins, &etabins[0], ntbins, &tagweight[0]);
  cout << "tagweight bin edges:" << endl; //---debug
  for(auto t:tagweight) cout << t << endl; //---debug
  //XXX; //---debug
  //cout << "#op: " << ops.size() << endl; //---debug
  for (size_t i = 0; i < ops.size(); i++) // loop in case there are uncorrelated systematics amongst WP
  {
    //XXX; //---debug
    //cout << "number of sys.: " << ops[i].sf_sys[0].size() << endl; //---debug
    //int k =0; //---debug
    for (it  = ops[i].sf_sys[0].begin(); it != ops[i].sf_sys[0].end(); it++) {
      if (mth2_sys.find(it->first) == mth2_sys.end()) 
      {
	//XXX; //---debug
	//k++; //---debug
	//cout << "iteration: " << k <<endl; //---debug
        mth2_sys[it->first] =  new TH3F((it->first).c_str(), (it->first).c_str(), npTbins, &pTbins[0], netabins, &etabins[0], ntbins, &tagweight[0]);
        setHists(mth2_sys[it->first]);
	//XXX; //---debug
      } 
      //XXX; //---debug
    }
    //XXX; //---debug

    for (it  = ops[i].sf_usys[0].begin(); it != ops[i].sf_usys[0].end(); it++){
      if (mth2_usys.find(it->first) == mth2_usys.end() ) 
      {
	XXX; //---debug
	cout << "##############################################################\n##############################################################\n" << endl; //---debug
	cout << "\n\nDEALING WITH USYS CASE\n" << endl; //---debug
	cout << (it->first).c_str() << endl; //---debug
	cout << "##############################################################\n##############################################################\n" << endl; //---debug
        mth2_usys[it->first] =  new TH3F((it->first).c_str(), (it->first).c_str(), npTbins,&pTbins[0], netabins, &etabins[0], ntbins, &tagweight[0]);
        setHists(mth2_usys[it->first]);
      }
    }
  }    

  //XXX; //---debug


  if(Is3D){// if (Is3D == true) ---> for 3D inputs, correlations are already taken into account => hists only have to contain the central value of the scale factor with the total uncertainty computed as the square root of the quadratic sum of all the uncertainties given in the input .txt file for each 3D (tagweight, pT, eta) bin 
    XXX; //---debug
    cout << "Is3D: " << Is3D << endl; //---debug
    double Sigma[ntbins][npTbins*netabins];
    double StatUnc[ntbins][npTbins*netabins];
    cout<< "ntbins x npTbins*netabins: " << ntbins << " x " << npTbins*netabins << " || " << npTbins << " || " << netabins <<endl; //---debug

    for (int i = 0; i < ntbins; i++){
      for (int kbin = 0; kbin < npTbins*netabins; kbin++){
	double SqSigma = 0.;
	double SqStat = 0.;
	map<string,double>::iterator it_sys;
	for (it = ops[i].sf_sys[kbin].begin(); it != ops[i].sf_sys[kbin].end(); it++){
	  if (((it->first).find("_stat_np_") != string::npos) && (flav == 5 || flav == 4)){
	    SqStat += (it->second)*(it->second);
	  }
	  else{
	    SqSigma += (it->second)*(it->second);
	  }
  	}
	for (it = ops[i].sf_usys[kbin].begin(); it != ops[i].sf_usys[kbin].end(); it++){
	  if (((it->first).find("_stat_np_") != string::npos) && (flav == 5 || flav == 4)){
	    SqStat += (it->second)*(it->second);
	  }
	  else{
	    SqSigma += (it->second)*(it->second);
	  }
  	}
	if (ops[i].sf_stat[kbin]){ //when stat. unc. are given with the central value
	  SqStat = ops[i].sf_stat[kbin]*ops[i].sf_stat[kbin];
	  XXX; //---debug
	  cout << "\n\n\n############################################################## \n##############################################################\n\n" << endl; //---debug
	  cout << "stat. unc.: " << i << " | " << kbin << " :: " << SqStat << " ---> " << ops[i].sf_stat[kbin] << endl; //---debug
	  cout << "\n\n############################################################## \n##############################################################\n\n\n" <<endl; //---debug
	}

	Sigma[i][kbin] = sqrt(SqSigma);
	StatUnc[i][kbin] = sqrt(SqStat);
	cout << "StatUnc[" << i << "][" << kbin << "] = " << StatUnc[i][kbin] << " || " << ops[i].sf_stat[kbin] << endl; //---debug
	cout << "Sigma[" << i << "][" << kbin << "]" <<endl; //---debug
      }
    }

    for (int kbin = 0; kbin < npTbins*netabins; kbin++){
      int ipt = kbin, ieta = 0;

      if(kbin >= npTbins){
	ieta = kbin/npTbins;
	ipt = ieta*npTbins;
      }

      for(int i = 0; i < ntbins; i++){
	//XXX; //---debug
	th2_sf->SetBinContent(ipt+1, ieta+1, i+1, ops[i].sf[kbin]); //need to check bin indices !! --> +1 ??
	th2_sf_withSyst->SetBinContent(ipt+1, ieta+1, i+1, ops[i].sf[kbin]);
	th2_sf_withSyst->SetBinError(ipt+1, ieta+1, i+1,StatUnc[i][kbin]+Sigma[i][kbin]); //StatUnc+Sigma for the total uncertainty
	th2_sf->SetBinError(ipt+1, ieta+1, i+1, StatUnc[i][kbin]); // StatUnc for the uncertainties whose name contains "stat" in it or stat. unc. given with the central value
	//XXX; //---debug
	map<string,TH3F*>::iterator it_mth2;
	//cout << "number of th2 for sys.: " << mth2_sys.size() << endl; //---debug
	//cout << "number of sys.: " << ops[i].sf_sys[kbin].size() << endl; //---debug
	for(it_mth2 = mth2_sys.begin(); it_mth2 != mth2_sys.end(); it_mth2++){
	  //XXX; //---debug
	  //cout << (it_mth2->first).c_str() << endl; //---debug
//	  cout << "syst.: " << it_mth2->first.c_str() << " || at: " << (kbin+1)*(i+1) << "/" << npTbins*netabins*ntbins << endl; //---debug
	  
	  if(ops[i].sf_sys[kbin].find(it_mth2->first)!=ops[i].sf_sys[kbin].end()){
//	    cout << "if loop" << endl; //---debug
//	    cout << it_mth2->first.c_str() << endl; //---debug
	    mth2_sys[it_mth2->first]->SetBinContent(ipt+1, ieta+1, i+1, ops[i].sf_sys[kbin][it_mth2->first]);	  
	  }
	  else if ((it_mth2->first).find("systematics")!=string::npos){
	    mth2_sys["systematics"]->SetBinContent(ipt+1, ieta+1, i+1, Sigma[i][kbin]);
	    XXX; //---debug
	    cout << "\n   ARE THE SYST. PROPERLY WRITTEN ?" << endl; //---debug
	    cout << "        " <<  mth2_sys["systematics"]->GetBinContent(ipt+1, ieta+1, i+1) << " || should be : " << Sigma[i][kbin] << endl; //---debug
	  }
//	  XXX; //---debug
	}
	for(it_mth2 = mth2_usys.begin(); it_mth2 != mth2_usys.end(); it_mth2++){
	  //XXX; //---debug
	  //cout << (it_mth2->first).c_str() << endl; //---debug
//	  cout << "syst.: " << it_mth2->first.c_str() << " || at: " << (kbin+1)*(i+1) << "/" << npTbins*netabins*ntbins << endl; //---debug
	  
	  if(ops[i].sf_usys[kbin].find(it_mth2->first)!=ops[i].sf_usys[kbin].end()){
//	    cout << "if loop" << endl; //---debug
//	    cout << it_mth2->first.c_str() << endl; //---debug
	    mth2_usys[it_mth2->first]->SetBinContent(ipt+1, ieta+1, i+1, ops[i].sf_usys[kbin][it_mth2->first]);	  
	  }
	  /*else if ((it_mth2->first).find("systematics")!=string::npos){
	    mth2_usys["systematics"]->SetBinContent(ipt+1, ieta+1, i+1, Sigma[i][kbin]);
	    XXX; //---debug
	    cout << "\n   ARE THE SYST. PROPERLY WRITTEN ?" << endl; //---debug
	    cout << "        " <<  mth2_sys["systematics"]->GetBinContent(ipt+1, ieta+1, i+1) << " || should be : " << Sigma[i][kbin] << endl; //---debug
	    }*/
//	  XXX; //---debug
	}

	XXX;
      }
    }
  } ////////////////// ---> 3D inputs' feature

  /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
  /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


  // -------------------------------------
  // systematics eigenvector decomposition
  // is handled in the CDI classes when
  // accessing calibration information
  // -------------------------------------

  // -------------
  // Write to file
  // -------------
  std::string fname = "out_";
  fname += flavour + (string)".root";
  TFile fout(fname.c_str(),"UPDATE");
  gDirectory->mkdir(config.Data());
  fout.cd(config.Data());

  map<string, double>::iterator itx;
  th2_sf->Write("SF");
  cout << "List of systematics :" << endl;
  for (map<string,TH3F*>::iterator it = mth2_sys.begin(); it != mth2_sys.end(); it++)
  {
    //XXX; //---debug
    cout << it->first << endl; //---debug
    mth2_sys[it->first]->Write();
  }
  for (map<string,TH3F*>::iterator it = mth2_usys.begin(); it != mth2_usys.end(); it++)
  {
    //XXX; //---debug
    cout << "\n\n" << endl; //---debug
    cout << it->first << endl; //---debug
    mth2_usys[it->first]->Write();
    cout << "\n\n" << endl; //---debug
  }
  cov_stat.Write("cov_stat");
  
  TNamed configuration("configuration",config.Data());
  configuration.Write("configuration");
  cout << "---> calibration configuration : " << configuration.GetTitle() << endl;
  fout.Close();
  cout << fname.c_str() << " has been written and closed" << endl; //---debug


  // ---------------
  // Draw some plots
  // ---------------
  if(drawPlots) {

    XXX; //---debug
    //cout << "HELLO PLOT" << endl; //---debug
    gStyle->SetOptStat(0);
    gStyle->SetLabelSize (0.045, "X");
    gStyle->SetLabelSize (0.03, "Y");
    gStyle->SetLegendBorderSize(0);
    gStyle->SetHistLineWidth(3);
    gStyle->SetHistLineColor(kBlack);
    gStyle->SetPadGridY(true);

    sfilePath << "figures/"
	      << flavour << "/"
	      << (jetcoll.find("EM") != string::npos ? "EM" : (jetcoll.find("VR") != string::npos ? "VR" : (jetcoll.find("PFlow")!=string::npos ? "PFlow" : "LC") ) )
	      << "/" << tagger << "/";
    gSystem->mkdir(sfilePath.str().c_str(),true);

    TCanvas *c = new TCanvas;
    TLegend *leg = 0;

    // SF plots in fixed tag weight bin
    if(netabins <2) {
      for(int t=0; t<ntbins; t++) {
	stringstream ss;
	ss << "SF [" << tagweight[t] << ", " << tagweight[t+1] << "] vs pt";

	TH1F sfvspt("sfvspt", ss.str().c_str(), npTbins, 0, npTbins);
	TH1F sfvsptb("sfvsptb", ss.str().c_str(), npTbins, 0, npTbins);
	for(int k=0; k<nkbins; k++) {
	  int ipt=k, ieta=0;
	  if (k>=npTbins) {
	    ieta = k/npTbins;
	    ipt -= ieta*npTbins;
	  }
	  double stat = th2_sf->GetBinError(ipt+1, ieta+1, t+1);
	  double syst = mth2_sys["systematics"]->GetBinContent(ipt+1,ieta+1,t+1);
	  sfvspt.SetBinContent(k+1,th2_sf->GetBinContent(ipt+1, ieta+1, t+1));
	  sfvsptb.SetBinContent(k+1,th2_sf->GetBinContent(ipt+1, ieta+1, t+1));
	  sfvspt.SetBinError(k+1,stat); // when stat. unc. are properly computed /////////
	  //sfvspt.SetBinError(k+1,0.00000001); // while you only care about total uncertainties /////////
	  sfvsptb.SetBinError(k+1,sqrt(stat*stat+syst*syst)); //stat. and syst. unc. must be summed quadratically
	  sfvspt.GetXaxis()->SetBinLabel(ipt+1, ops[0].pt[ipt].c_str());
	  sfvsptb.GetXaxis()->SetBinLabel(ipt+1, ops[0].pt[ipt].c_str());
	  // set the style
	  sfvsptb.SetFillColorAlpha(kSpring+10,alpha);
	  sfvsptb.SetMarkerStyle(20);
	}


	//set y axis range
	if (flavour == "beauty" || flavour == "bottom"){ 
	  sfvspt.SetAxisRange(.4, 1.9, "Y");
	  sfvsptb.SetAxisRange(.4, 1.9, "Y");
	}
	else if (flavour == "charm" || flavour == "tau"){
	  sfvspt.SetAxisRange(.4, 2., "Y");
	  sfvsptb.SetAxisRange(.4, 2., "Y");
	}
	else {
	  sfvspt.SetAxisRange(-1.4, 5., "Y");
	  sfvsptb.SetAxisRange(-1.4, 5., "Y");
	}


	stringstream shistTitle;
	shistTitle << sfilePath.str() << "sf_vs_pt_tagweightbin_" << t;
	string histTitle = shistTitle.str();
	sfvsptb.Draw("E2"); //E2
	sfvspt.Draw("SAME"); //SAME
	leg = new TLegend(0.15,0.75,0.3,0.85);
	leg->AddEntry(&sfvsptb, "Stat+Syst", "f"); // box
	leg->AddEntry(&sfvspt, "Stat", "lpe"); // error bars
	leg->Draw();
	printCanvas(c, histTitle);
	c->Clear();
	leg->Clear();
      }
    }


    // Scale Factors and efficiencies per tag weight bin
    map<string,TH1F*> mth1_sf;
    map<string,TH1F*> mth1_sfb; // stat+systematic error bands
    TH2F sf("sf", "SF", ntbins, &tagweight[0], nkbins,0,nkbins);
    TH2F sfe("sfe", "SF Error", ntbins, &tagweight[0], nkbins,0,nkbins);
    sf.GetXaxis()->SetTitle("Tagweight");
    sfe.GetXaxis()->SetTitle("Tagweight");

    // plots in fixed kinematic bins
    for (int kbin=0; kbin<nkbins; kbin++) {
      // set coordinates
      int ipt=kbin, ieta=0;
      if (kbin>=npTbins) {
	ieta = kbin/npTbins;
	ipt -= ieta*npTbins;
      }

      c->SetLogz();
      c->SetLogy();

      // set th1 histos
      stringstream shistTitle;
      shistTitle << etabins[ieta] << "<eta<" << etabins[ieta+1] << ":" << pTbins[ipt] << "<pT<" << pTbins[ipt+1];
      string histTitle = shistTitle.str();

      /*
      // Data, MC ref and MC sample efficiencies
      TH1F effdata("effdata", histTitle.c_str(),   ntbins, 0, ntbins);
      TH1F effmcref("effmcref", histTitle.c_str(), ntbins, 0, ntbins);
      TH1F effmcsam("effmcsam", histTitle.c_str(), ntbins, 0, ntbins);
      effdata.GetYaxis()->SetRangeUser(1.e-5,1.2);
      effmcref.GetYaxis()->SetRangeUser(1.e-5,1.2);
      effmcsam.GetYaxis()->SetRangeUser(1.e-5,1.2);
      effdata.SetLineColor(kBlack);
      effmcref.SetLineColor(kAzure+1);
      effmcsam.SetLineColor(kPink-3);
      for(int t=0; t<ntbins; t++) {
	effdata.SetBinContent(t+1,binStat[t][kbin].pdt);
	effmcref.SetBinContent(t+1,binStat[t][kbin].pdt/binStat[t][kbin].sf);
	stringstream sbinname;
	sbinname << (string)"[" << tagweight[t] << (string)"; " << tagweight[t+1] << (string)"]";
	effdata.GetXaxis()->SetBinLabel(t+1, sbinname.str().c_str());
	effmcref.GetXaxis()->SetBinLabel(t+1, sbinname.str().c_str());
      }

      leg = new TLegend(0.15,0.15,0.4,0.25);
      leg->AddEntry(&effdata, "Efficiency data", "f");
      leg->AddEntry(&effmcref, "Efficiency MC ref", "f");

      effdata.Draw();
      effmcref.Draw("SAME");

      leg->Draw();
      stringstream sfileTitle;
      sfileTitle << sfilePath.str();
      sfileTitle << "eff_" << etabins[ieta] << "_eta_" << etabins[ieta+1] << "_";
      if(pTbins[ipt] < 100.)
	sfileTitle << "0";
      sfileTitle << pTbins[ipt] << "_pT_" << pTbins[ipt+1];
      printCanvas(c, sfileTitle.str());
      c->Clear();
      leg->Clear();
      */
      c->SetLogy(0);

      // statistical errors
      mth1_sf[histTitle] = new TH1F(histTitle.c_str(),histTitle.c_str(),ntbins,0,ntbins);
      mth1_sf[histTitle]->GetXaxis()->SetTitle("Tagweight");
      mth1_sf[histTitle]->GetYaxis()->SetTitle("SF");
      if (flavour == "bottom" || flavour == "beauty")
	mth1_sf[histTitle]->GetYaxis()->SetRangeUser(.4, 1.9);
      else if (flavour == "charm" || flavour == "tau")
	mth1_sf[histTitle]->GetYaxis()->SetRangeUser(.4, 2.);
      else mth1_sf[histTitle]->GetYaxis()->SetRangeUser(-1.4, 5.);

      // systematics+statistical errors
      mth1_sfb[histTitle] = new TH1F(histTitle.c_str(),histTitle.c_str(),ntbins,0,ntbins);
      //mth1_sfb[histTitle]->GetXaxis()->SetTitle("Tagweight");
      mth1_sfb[histTitle]->GetXaxis()->SetTitle("MV2c10 b-tagging efficiency");
      mth1_sfb[histTitle]->GetYaxis()->SetTitle("SF");
      if (flavour == "bottom" || flavour == "beauty")
	mth1_sfb[histTitle]->GetYaxis()->SetRangeUser(.4, 1.9);
      else if (flavour == "charm" || flavour == "tau")
	mth1_sfb[histTitle]->GetYaxis()->SetRangeUser(.4, 2.);
      else mth1_sfb[histTitle]->GetYaxis()->SetRangeUser(-1.4, 5.);
      mth1_sfb[histTitle]->SetFillColorAlpha(kSpring+10,alpha);
      mth1_sfb[histTitle]->SetMarkerStyle(20);

      // set th2 histos
      stringstream sbinTitle;
      sbinTitle << "#splitline{" << etabins[ieta] << "<|#eta|<" << etabins[ieta+1] << "}{" << pTbins[ipt] << "<pT<" << pTbins[ipt+1] << "}";
      string binTitle = sbinTitle.str();
      sf.GetYaxis()->SetBinLabel(kbin+1, binTitle.c_str());
      sfe.GetYaxis()->SetBinLabel(kbin+1, binTitle.c_str());
    }

    for (int ipt=0; ipt<th2_sf->GetNbinsX(); ipt++) {
      for (int ieta=0; ieta<th2_sf->GetNbinsY(); ieta++) {

	stringstream shistTitle, sfileTitle;
	shistTitle << etabins[ieta] << "<eta<" << etabins[ieta+1] << ":" << pTbins[ipt] << "<pT<" << pTbins[ipt+1];

	// find a way to recursively create the path
	sfileTitle << sfilePath.str();
	sfileTitle << etabins[ieta] << "_eta_" << etabins[ieta+1] << "_";
	if(pTbins[ipt] < 100.)
	  sfileTitle << "0";
	sfileTitle << pTbins[ipt] << "_pT_" << pTbins[ipt+1];
	string histTitle = shistTitle.str();
	string fileTitle = sfileTitle.str();

	for (int i=0; i<ntbins; i++) {
	  // fill th1f
	  // default = statistical errors
	  stringstream sbinname;
	  //sbinname << "[" << tagweight[i] << "; " << tagweight[i+1] << "]";
	  if (i==0)
	    sbinname << "[100\%-85\%]";
	  if (i==1)
	    sbinname << "[85\%-77\%]";
	  if (i==2)
	    sbinname << "[77\%-70\%]";
	  if (i==3)
	    sbinname << "[70\%-60\%]";
	  if (i==4)
	    sbinname << "[60\%-0\%]";
	  double stat = th2_sf->GetBinError(ipt+1,ieta+1,i+1);
	  mth1_sf[histTitle]->SetBinContent(i+1,th2_sf->GetBinContent(ipt+1,ieta+1,i+1));
	  mth1_sf[histTitle]->SetBinError(i+1,stat); //to be used if stat. unc. are properly isolated/computed from the list of unc. /////////
	  //mth1_sf[histTitle]->SetBinError(i+1,0.00000001); // if only the total unc. are considered /////////
	  mth1_sf[histTitle]->GetXaxis()->SetBinLabel(i+1,sbinname.str().c_str());
	  if (flavour == "bottom" || flavour == "beauty")
	    mth1_sf[histTitle]->SetAxisRange(.4, 1.9, "Y");
	  else if (flavour == "charm" || flavour == "tau")
	    mth1_sf[histTitle]->SetAxisRange(.4, 2., "Y");
	  else mth1_sf[histTitle]->SetAxisRange(-1.4, 5., "Y");

	  // systematic+statistical errors
	  double syst = mth2_sys["systematics"]->GetBinContent(ipt+1,ieta+1,i+1);
	  //XXX; //---debug
	  //cout << syst << endl; //---debug
	  mth1_sfb[histTitle]->SetBinContent(i+1,th2_sf->GetBinContent(ipt+1,ieta+1,i+1));
	  mth1_sfb[histTitle]->SetBinError(i+1,sqrt(stat*stat+syst*syst)); 
	  //mth1_sfb[histTitle]->SetBinError(i+1,syst); //syst. is already equal to the total uncertainty (stat. + syst.) for the 3D input
	  mth1_sfb[histTitle]->GetXaxis()->SetBinLabel(i+1,sbinname.str().c_str());
	  if (flavour == "bottom" || flavour == "beauty")
	    mth1_sfb[histTitle]->SetAxisRange(.4, 1.9, "Y");
	  else if (flavour == "charm" || flavour == "tau")
	    mth1_sfb[histTitle]->SetAxisRange(.4, 2., "Y");
	  else mth1_sfb[histTitle]->SetAxisRange(-1.4, 5., "Y");

	  //XXX; //---debug
	  //cout << mth1_sfb[histTitle]->GetBinContent(i+1) << " || " << mth1_sfb[histTitle]->GetBinError(i+1) << endl; //---debug

	  // fill th2f --> difference between fill(weight) and setbincontent ?
	  sf.SetBinContent(i+1,ieta*npTbins+ipt+1,th2_sf->GetBinContent(ipt+1,ieta+1,i+1));
	  sf.GetXaxis()->SetBinLabel(i+1,sbinname.str().c_str());
	  sfe.SetBinContent(i+1,ieta*npTbins+ipt+1,th2_sf->GetBinError(ipt+1,ieta+1,i+1));
	  sfe.GetXaxis()->SetBinLabel(i+1,sbinname.str().c_str());
	}

	leg = new TLegend(0.15,0.75,0.3,0.85);
	leg->AddEntry(mth1_sfb[histTitle], "Stat+Syst", "f"); // box
	leg->AddEntry(mth1_sf[histTitle], "Stat", "lpe"); // error bars

	mth1_sfb[histTitle]->Draw("E2");
	mth1_sf[histTitle]->Draw("SAME");
	leg->Draw();

	printCanvas(c, fileTitle);
	c->Clear();
	leg->Clear();
	//mth1_sfb[histTitle]->Write();
	delete  mth1_sf[histTitle];    mth1_sf[histTitle] = NULL;
	delete  mth1_sfb[histTitle];   mth1_sfb[histTitle] = NULL;
      }
    }

    gStyle->SetOptStat(0);

    sf.Draw("colz,text");
    printCanvas(c, "figures/sf");
    sfe.Draw("colz,text");
    printCanvas(c,"figures/sferror");
    cov_stat.Draw("colz");
    printCanvas(c, "figures/cov_stat");

    delete c;
    delete leg;
    c = NULL;
    leg = NULL;
    mth1_sf.clear();
    mth1_sfb.clear();
  }

  // -------------------------------------------
  // Write to CDI files --> myBuidContainerNew.C
  // -------------------------------------------

  // Delete some pointers
  delete th2_sf; th2_sf = NULL;
  
}

/*!
  \brief Print the canvas to image files
  \param c canvas name
  \param filename name of the file to be written
*/
void printCanvas(TCanvas *c, string filename)
{
  // c->Print( ((string)filename+".eps").c_str() );
  c->Print( ((string)filename+".pdf").c_str() );
  // c->Print( ((string)filename+".png").c_str() );
}

/*!
  \brief Covariance matrix computation
  \param Binned tagweight information
  \return Diagonal covariance matrix elements
*/
double Vii(binstat bin_i, double sumVkk, double vscale_i)
{
  double p_i   = bin_i.pdt;
  double pmc_i = bin_i.pmc;
  double v_i   = bin_i.v;
  double ntot  = bin_i.ntot;

  double Vii = ((1-2*p_i)*v_i+pow(p_i,2)*sumVkk)/pow(ntot,2);
  Vii /= (pmc_i*pmc_i);
  Vii *= vscale_i*vscale_i;

  return Vii;
}

/*!
  \brief Covariance matrix computation
  \param Binned tagweight information
  \return Non diagonal covariance matrix elements
*/
double Vij(binstat bin_i, binstat bin_j, double sumVkk, double vscale_i, double vscale_j)
{
  double p_i   = bin_i.pdt;
  double pmc_i = bin_i.pmc;
  double v_i   = bin_i.v;

  double p_j   = bin_j.pdt;
  double pmc_j = bin_j.pmc;
  double v_j   = bin_j.v;

  double ntot  = bin_j.ntot;
  if( verbose and (int) bin_i.ntot != (int)bin_j.ntot) {
    cout << "DETECTED UNCONSISTENCY" << endl;
    cout << "bin i " << bin_i.ntot << "bin j " << bin_j.ntot << endl;
  }

  double Vij = (-p_j*v_i - p_i*v_j + p_i*p_j*sumVkk)/pow(ntot,2);
  Vij /= (pmc_i*pmc_j);
  Vij *= vscale_i*vscale_j;

  return Vij;
}

/*!
  \brief Parsing function
  \param sbins Information as a std::string
  \return Numerical values
*/
vector<double> getBins(vector<string> sbins)
{
  vector<double> bins;
  for(int i=0; i<(int)sbins.size(); i++) {
    string ss = sbins[i];
    int i1 = ss.find("<");
    int i2 = ss.find("<", i1+1);

    double low =atof(ss.substr(0,i1).c_str());
    double hig =atof(ss.substr(i2+1).c_str());

    bins.push_back(low);
    bins.push_back(hig);
  }

  sort(bins.begin(), bins.end());
  bins.erase( unique( bins.begin(), bins.end() ), bins.end() );

  return bins;
}

/*!
  \brief Setup histograms
  \param h TH3F histogram
*/
void setHists(TH3F *h)
{
  h->GetXaxis()->SetTitle("pt");
  h->GetYaxis()->SetTitle("abseta");
  h->GetZaxis()->SetTitle("tagweight");
}
