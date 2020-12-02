/*!
   \file operatingpoint3D.h
   \brief Structure for 3D Operation Point information
*/

#ifndef OPERATINGPOINT3D_H
#define OPERATINGPOINT3D_H

#include <vector>
#include <map>

using namespace std;

/** 
\struct op_3D
\brief Cumulative calibration result of a given WP
\note Information for every working/operating points as defined from cumulative distributions
*/
struct op_3D{ // !! WARNING !! : may give conflict with op as defined in operatingpoint.h => do not include both operatingpoint.h and operatingpoint3D.h in the same header

  //in these maps the double type label is an efficiency (from eff) to address each bin to the right OP 

  map<int, vector<string>> pt;                       /*!< pT bin */
  map<int, vector<string>> eta;                      /*!< eta bin */
  map<int, vector<double>> ntag;                     /*!< Number of tags */
  map<int, vector<double>> n;                        /*!< Number of jets for the inclusive WP */
  map<int, vector<double>> effMC;                    /*!< Monte-Carlo tagging efficiency for the */
  map<int, vector<double>> sig_ntag;                 /*!< Number of tags uncertainty */
  map<int, vector<double>> sig_n;                    /*!< Number of jets uncertainty */
  map<int, vector<double>> sf;                       /*!< Cumulative Scale Factor */
  map<int, vector<map<string,double>>> sf_sys;     /*!< Systematic uncertainties on the cumulative Scale Factor */
  map<int, vector<map<string,double>>> sf_usys;    /*!< Systematic uncertainties on the cumulative Scale Factor */
  map<int, vector<double>> sf_stat;                  /*!< Cumulative Scale Factor uncertainty */
  map<int, vector<double>> extfact;
  map<int, vector<double>> extratio;
  bool Is3D;                               //! true if WP is given as a bin parameter in .txt file input
  vector<int> eff;                      //! WP values taken as string to tag some map elements --- (list of the key values for the previous mapped elements) -> key values of maps
  vector<string> wp;                       //! WP bin
  map<int, double> m_wp_eff; //! the boundary value of the tagger for a given WP/b-tagging efficiency (tagweight bin edge) stored as a map
  vector<double> wp_eff; //! id. but stored as a vector whose elements are ordered following WPs (85,77,70,60)
};

/*void displayOP3D(op_3D op3D, char* opt = "all"){
  if (opt == "all" || opt == "eff")
    if (!op3D.eff.empty()){
      for(int i = 0; i < op3D.eff.size(); i++)
	cout << "op_3D::eff[" << i << "]: " << op3D.eff[i] << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "wp")
    if (!op3D.wp.empty()){
      for (int i = 0; i < op3D.wp.size(); i++)
	cout << "op_3D::wp[" << i << "]: " << op3D.wp << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "pt")
    if (!op3D.pt.empty()){
      map<int, vector<string>>::iterator it;
      for (it = op3D.pt.begin(); it != op3D.pt.end(); it++)
	for (int i = 0; i < op3D.pt[it->first].size(); i++)
	  cout << "op_3D::pt[key==" << it->first << "][" << i << "]: " << it->second[i] << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "eta")
    if (!op3D.eta.empty()){
      map<int, vector<string>>::iterator it;
      for (it = op3D.eta.begin(); it != op3D.eta.end(); it++)
	for (int i = 0; i < op3D.eta[it->first].size(); i++)
	  cout << "op_3D::eta[key==" << it->first << "][" << i << "]: " << it->second[i] << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "sf")
    if(!op3D.sf.empty()){
      map<int, vector<string>>::iterator it;
      for (it = op3D.sf.begin(); it != op3D.sf.end(); it++)
	for (int i = 0; i < op3D.sf[it->first].size(); i++)
	  cout << "op_3D::sf[key==" << it->first << "][" << i << "]: " << it->second[i] << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "sf_sys")
    if(!op3D.sf_sys.empty()){
      map<int, vector<string>>::iterator it;
      for (it = op3D.sf_sys.begin(); it != op3D.sf_sys.end(); it++)
	for (int i = 0; i < op3D.sf_sys[it->first].size(); i++)
	  cout << "op_3D::sf_sys[key==" << it->first << "][" << i << "]: " << it->second[i] << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "sf_usys")
    if(!op3D.sf_usys.empty()){
      map<int, vector<string>>::iterator it;
      for (it = op3D.sf_usys.begin(); it != op3D.sf_usys.end(); it++)
	for (int i = 0; i < op3D.sf_usys[it->first].size(); i++)
	  cout << "op_3D::sf_usys[key==" << it->first << "][" << i << "]: " << it->second[i] << endl;
      cout << "\n" << endl;
    }
  if (opt == "all" || opt == "sf_stat")
    if(!op3D.sf_stat.empty()){
      map<int, vector<string>>::iterator it;
      for (it = op3D.sf_stat.begin(); it != op3D.sf_stat.end(); it++)
	for (int i = 0; i < opD.sf_stat[it->first].size(); i++)
	  cout << "op_3D::sf_stat[key==" << it->first << "][" << i << "]: " << it->second[i] << endl;
      cout << "\n" << endl;
    }
      
}*/

#endif
