/*!
   \file readfile.h
   \brief Retrieve calibration results from text files
*/

#ifndef READFILE_3D_H
#define READFILE_3D_H

#include <iostream>
#include <fstream>
#include <string>

#include <TH1.h>
#include <TH2.h>
#include <TH3.h>
#include <TFile.h>
#include <TString.h>

//#include "operatingpoint.h"
#include "operatingpoint3D.h" //--->TimTim's feature
#include "workingpointefficiencies.h" //--->TimTim's feature
#include "readfile.h" //---> to get vector<string> substrings()

#ifndef XXX
#define XXX std::cout<< "I am here : " << __FILE__ << ": " << __LINE__ << std::endl;
#endif

bool verbose_read_3D = false; /*!< Print log while sparsing the text file */

using namespace std;

//vector<string> substrings(string source, string beg, string del, string end);

/*!
   \brief Retrieve informations from text files following the bTagging result conventions
   \param xfile  Text file path and name for a given WP
   \param tmp     Calibration result to fill
   \return operatingpoint object containing the cumulative calibration results for the given WP
*/
void readfile3D(string xfile, op_3D& tmp){
  
  map<string, double> *map_tmp;
  map<string, double> *mapu_tmp;
  char str[256];
  
  ifstream file(xfile.c_str());
  
  double sf_val, sf_stat;
  string previous_line;
  string opLine;
  
  WP wpEff;
  string opEff;
  int OPlabel; // label used to identify a single OP in the 3D input which contains all values for all OPs 

  while(file.getline(str,256)) {
    
    string ss(str,strlen(str));
    vector<string> sub = substrings(ss,"(",",",")");
    
    if (ss.find("FixedCutBEff") != string::npos){
      opLine = ss;
      int Eps=999;
      for (int i=0; i<sub.size(); i++){
	size_t found_tw = sub[i].find("tagweight");
	if (found_tw != string::npos){
	  if(sub[i].find("tagweight<FixedCutBEff_85")!=string::npos){
	    Eps = 100;	    
	  }
	  else if (sub[i].find("FixedCutBEff_85<tagweight<FixedCutBEff_77")!=string::npos){
	    Eps = 85;
	  }
	  else if (sub[i].find("FixedCutBEff_77<tagweight<FixedCutBEff_70")!=string::npos){
	    Eps = 77;
	  }
	  else if (sub[i].find("FixedCutBEff_70<tagweight<FixedCutBEff_60")!=string::npos){
	    Eps = 70;
	  }
	  else if (sub[i].find("FixedCutBEff_60<tagweight")!=string::npos){
	    Eps = 60;
	  }
	  if(verbose_read_3D){
	    XXX; //---debug
	    cout << "Eps read: " << Eps << endl; //---debug
	  }
	  if (find(tmp.eff.begin(),tmp.eff.end(),Eps)==tmp.eff.end()){ // to avoid repetitions (see std::find() C++ reference for more details)
	    tmp.eff.push_back(Eps);      // each time it reads an efficiency its value gets stored in Eps until the next occurence of FixedCutBEff_<#Eps> then is copied as an OP efficiency in tmp.eff
	    if(verbose_read_3D){
	      XXX; //---debug
	      cout << "Eps stored: " << tmp.eff[tmp.eff.size()-1] << endl; //---debug
	    }	  
	  }
	}

	OPlabel = Eps;
      }

    }

    if ((ss.find("meta_data") != string::npos) && (ss.find("TagWeightBinEdge") != string::npos)){
      if(ss.find("FixedCutBEff_85") != string::npos)
	tmp.m_wp_eff[85] = stod(sub[2]);
      else if(ss.find("FixedCutBEff_77") != string::npos)
	tmp.m_wp_eff[77] = stod(sub[2]);
      else if(ss.find("FixedCutBEff_70") != string::npos)
	tmp.m_wp_eff[70] = stod(sub[2]);
      else if(ss.find("FixedCutBEff_60") != string::npos)
	tmp.m_wp_eff[60] = stod(sub[2]);
    }
    
    if (ss.find("}") != string::npos and previous_line.find("}") != string::npos)
      continue;
    
    if (ss.find("Op")!=string::npos) continue;

    if (ss.find("bin(")!=string::npos) {
      tmp.pt[OPlabel].push_back(sub[0]);
      tmp.eta[OPlabel].push_back(sub[1]);
      if(sub.size()>2){ //---> beginning TimTim's feature : sub.size()= nb of string separated by a "," between the "(" and ")" following bin in the input .txt file
	tmp.Is3D = true; 
	tmp.wp.push_back(sub[2]); 
      } 
      else { 
	tmp.Is3D = false; 
      } //---> end TimTim's feature
      map_tmp  = new map<string, double>;
      mapu_tmp = new map<string, double>;
    }
    
    if (ss.find("central_value")!=string::npos) {
      sf_val =  atof(sub[0].c_str());
      sf_stat = atof(sub[1].c_str());
      if (ss.find("%")!=string::npos) sf_stat = sf_stat/100.*sf_val;
      tmp.sf[OPlabel].push_back(sf_val);
      tmp.sf_stat[OPlabel].push_back(sf_stat);
    }
    
    if (ss.find("extrap ratio")!=string::npos && ss.find("meta_data")!=string::npos) {
      double valx = atof(sub[1].c_str());
      tmp.extratio[OPlabel].push_back(valx);
    }
    
    if (ss.find("extrap factor")!=string::npos) {
      double val1 =  atof(sub[1].c_str());
      tmp.extfact[OPlabel].push_back(val1);
    }
    
    if ( (ss.find("N jets tagged")!=string::npos)or
    (ss.find("N_jets tagged")!=string::npos) ) {
      double val1 =  atof(sub[1].c_str());
      double val2 =  atof(sub[2].c_str());
      tmp.ntag[OPlabel].push_back(val1);
      tmp.sig_ntag[OPlabel].push_back(val2);
    }
    
    if ( (ss.find("N jets total")!=string::npos)or
    (ss.find("N_jets total")!=string::npos) ) {
      double val1 =  atof(sub[1].c_str());
      double val2 =  atof(sub[2].c_str());
      tmp.n[OPlabel].push_back(val1);
      tmp.sig_n[OPlabel].push_back(val2);
    }
    
    if ( (ss.find("effRefMC")!=string::npos)or (ss.find("EffRefMC")!=string::npos)) {
      double val1 =  atof(sub[1].c_str());
      tmp.effMC[OPlabel].push_back(val1);
      cout << "you are using MC efficiencies provided by the input files => you HAVE TO MAKE SURE THESE VALUE ARE CONSISTENT with ntag/(n*sf)" << endl;
    }
    
    if (ss.find("usys")!=string::npos) {
      string sname = sub[0];
      double tmp = atof(sub[1].c_str());
      if (ss.find("%")!=string::npos) tmp = tmp/100.*sf_val;
      mapu_tmp->insert(pair<std::string,double>(sname,tmp));
    }
    
    if (ss.find("sys")!=string::npos and ss.find("usys")==string::npos) {
      string sname = sub[0];
      if (sname == "extrapolationfromcharm") sname = "extrapolation from charm";
      double tmp = atof(sub[1].c_str());
      if (ss.find("%")!=string::npos) tmp = tmp/100.*sf_val;
      map_tmp->insert(pair<std::string,double>(sname,tmp));
    }
    
    
    if (ss.find("}")!=string::npos) {
      tmp.sf_sys[OPlabel].push_back(*map_tmp);
      tmp.sf_usys[OPlabel].push_back(*mapu_tmp);
    }
    
    previous_line = ss;
  }

  //XXX;

  //! outside from the previous loop because tmp.m_wp_eff has to be properly filled first
  tmp.wp_eff.push_back(tmp.m_wp_eff[85]);
  tmp.wp_eff.push_back(tmp.m_wp_eff[77]);
  tmp.wp_eff.push_back(tmp.m_wp_eff[70]);
  tmp.wp_eff.push_back(tmp.m_wp_eff[60]);

  
  if((int)tmp.effMC[OPlabel].size() == 0)
  tmp.effMC[OPlabel].resize((int)tmp.n[OPlabel].size(),0);

  //XXX;
}


/*!
   \brief Retrieve tokens from a source string
   \param source  Initial string
   \param beg     Symbol to start parsing
   \param end     Symbol to stop parsing
   \param del     Symbol delimiting tokens
   \return vector<string> of all retrieved tokens
*/
//vector<string> substrings(string source, string beg, string del, string end)
//{
//  vector<string> sub;
//  int b = source.find(beg.c_str());
//  int e = source.find(end.c_str());
//  string substring = source.substr(b+1,e-b-1);
//  substring = TString(substring).ReplaceAll(" ","");
//
//  while(substring.find(del.c_str()) != string::npos) {
//    int i = substring.find(del.c_str());
//    string ss = substring.substr(0, i);
//    sub.push_back(ss);
//    substring = substring.substr(i+1, e-i-1);
//  }
//  sub.push_back(substring);
//  
//  return sub;
//}
#endif
