/*!
   \file readWP.h
   \brief Retrieve WP binning from 3D input .txt files
*/

#ifndef READWP_H
#define READWP_H

#include <iostream>
#include <fstream>
#include <string>

#include <TH1.h>
#include <TH2.h>
#include <TH3.h>
#include <TFile.h>
#include <TString.h>

//#include "operatingpoint.h"
#include "operatingpoint3D.h" 
#include "readfile.h" //---> to get vector<string> substrings()

//#define XXX std::cout<< "I am here: " << __FILE__ << ": " << __LINE__ << std::endl;

bool verbose_read_WP = false; /*!< Print log while sparsing the text file */

using namespace std;

//vector<string> substrings(string source, string beg, string del, string end);

/*!
   \brief Retrieve informations from text files following the bTagging result conventions
   \param xfile  Text file path and name for a given WP
   \param tmp     Calibration result to fill
   \return operatingpoint object containing the cumulative calibration results for the given WP
*/
void readWP(string xfile, WP& tmp){
  
  map<string, double> *map_tmp;
  map<string, double> *mapu_tmp;
  char str[256];
  
  ifstream file(xfile.c_str());
  
  double sf_val, sf_stat;
  string previous_line;
  string opLine;
  int cutBeff_index=0;
  string opEff;

  while(file.getline(str,256)) {
    
    string ss(str,strlen(str)); // ss is the current read line of the .txt file 
    vector<string> sub = substrings(ss,"(",",",")");
    
    if ((ss.find("bin(") != string::npos)){
      int Eps=999;
      if(verbose_read_WP){
	XXX; //---debug
	cout << ss.c_str() << endl; //---debug
	cout << sub[2].c_str() << endl; //---debug
      }
      for (int i=0; i<sub.size(); i++){
	size_t found_tw = sub[i].find("tagweight");
	if (found_tw != string::npos){
	  if(sub[i].find("tagweight<FixedCutBEff_85")!=string::npos){
	    Eps = 100;
	    if(verbose_read_WP){	
	      XXX; //---debug
	      cout << "Eps: " << Eps << endl; //---debug
	    }
	  }
	  else if (sub[i].find("FixedCutBEff_85<tagweight<FixedCutBEff_77")!=string::npos){
	    Eps = 85;
	    if(verbose_read_WP){
	      XXX; //---debug
	      cout << "Eps: " << Eps << endl; //---debug
	    }
	  }
	  else if (sub[i].find("FixedCutBEff_77<tagweight<FixedCutBEff_70")!=string::npos){
	    Eps = 77;
	    if(verbose_read_WP){
	      XXX; //---debug
	      cout << "Eps: " << Eps << endl; //---debug
	    }
	  }
	  else if (sub[i].find("FixedCutBEff_70<tagweight<FixedCutBEff_60")!=string::npos){
	    Eps = 70;
	    if(verbose_read_WP){
	      XXX; //---debug
	      cout << "Eps: " << Eps << endl; //---debug
	    }
	  }
	  else if (sub[i].find("FixedCutBEff_60<tagweight")!=string::npos){
	    Eps = 60;
	    if(verbose_read_WP){
	      XXX; //---debug
	      cout << "Eps: " << Eps << endl; //---debug
	    }
	  }
	  if(verbose_read_WP){
	    XXX; //---debug
	    cout << "Eps read: " << Eps << endl; //---debug
	  }
	  if (find(tmp.eff.begin(),tmp.eff.end(),Eps)==tmp.eff.end()){ // to avoid repetitions (see std::find() C++ reference for more details)
	    tmp.eff.push_back(Eps);      // each time it reads an efficiency its value gets stored in Eps until the next occurence of FixedCutBEff_<#Eps> then is copied as an OP efficiency in tmp.eff
	    if(verbose_read_WP){
	      XXX; //---debug
	      cout << "Eps stored: " << tmp.eff[tmp.eff.size()-1] << endl; //---debug
	    }
	  }
	}
      }
    }
    if ((ss.find("meta_data") != string::npos) && (ss.find("TagWeightBinEdge") != string::npos)){
      //cout << sub[2] << endl; //---debug
      cout << stod(sub[2]) <<endl; //---debug
      if(ss.find("FixedCutBEff_85") != string::npos)
	tmp.cut[85] = stod(sub[2]);
      else if(ss.find("FixedCutBEff_77") != string::npos)
	tmp.cut[77] = stod(sub[2]);
      else if(ss.find("FixedCutBEff_70") != string::npos)
	tmp.cut[70] = stod(sub[2]);
      else if(ss.find("FixedCutBEff_60") != string::npos)
	tmp.cut[60] = stod(sub[2]);
    }

  }
  tmp.vcut.push_back(tmp.cut[85]);
  tmp.vcut.push_back(tmp.cut[77]);
  tmp.vcut.push_back(tmp.cut[70]);
  tmp.vcut.push_back(tmp.cut[60]);
  cout << "ot of loop" <<endl; //---debug
  cout<< tmp.cut[85] <<endl; //---debug
  cout<< tmp.cut[77] <<endl; //---debug
  cout<< tmp.cut[70] <<endl; //---debug
  cout<< tmp.cut[60] <<endl; //---debug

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
