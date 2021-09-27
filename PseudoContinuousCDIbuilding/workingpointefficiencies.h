/*!
   \file operatingpoint.h
   \brief Structure for Operation Point information
*/

#ifndef WORKINGPOINTEFFICIENCIES_H
#define WORKINGPOINTEFFICIENCIES_H

#include <string>
#include <vector>
#include <map>

using namespace std;

/** 
\struct op
\brief Cumulative calibration result of a given WP
\note Information for every working/operating points as defined from cumulative distributions
*/
struct WP{
  vector<int> eff; //vector containing the efficiencies (extracted from FixedCutBEff[...] string then converted into a float/int 
  vector<string> seff; // efficiencies kept as string -- not implemented
  map<int, double> cut; //! value of the tagger for a given efficiency boundary key_value={85,77,70,60}
  vector<double> vcut; //! id. but stored in a vector following the order {85,77,70,60}
};

#endif
