/*!
   \file computecomp.h
   \brief Compute the tagweight binned information from inclusive WP
*/

#ifndef COMPUTECOMP_H
#define COMPUTECOMP_H

#include <vector>
#include <math.h>

#include "operatingpoint.h"
#include "binstat.h"

//#define XXX std::cout<< "I am here: " << __FILE__ << ": " << __LINE__ << std::endl;

/*!
Compute the statistical information on a tag bin
from the cumulative working points and return it
as a binstat object as defined in binstat.h
*/

using namespace std;

/*!
   \brief Compute the tagweight binned information from inclusive WP
   \param ops Inclusive WP calibration results
   \param kbin Kinematic bin index
   \param i Tagweight bin index
   \pre Read the inclusive calibration results
   \return binstat object with the pseudo-continuous calibration of one tagweight bin
*/
binstat compute_comp(vector<op> ops, int kbin, int i, bool lremove_extra = false){
  
  //cout << i << endl; //---debug

  double pdt, pmc, sf, v, ntot;
  double epsmc_i,   epsdata_i,   sf_i;
  double epsmc_ip1, epsdata_ip1, sf_ip1;
  
  //cout << lremove_extra << endl; //---debug

  if (lremove_extra) {
    for (int j=0; j<(int)ops.size(); j++) {
      for (int k=0; k<(int)ops[j].sf.size(); k++) {
        ops[j].sf[k] /= ops[j].extfact[k];
      }
    }
  }

  if (i==0) 
  {
    //XXX; //---debug
    //cout << "i==0" << endl; //---debug
    epsmc_i     = 1;
    epsdata_i   = 1;
    sf_i        = 1;
    //cout << "hello" << endl; //---debug
    if(i<ops.size()){
      //XXX; //---debug
      if(kbin<ops[i].ntag.size() && kbin<ops[i].n.size() && kbin<ops[i].effMC.size()) {
	//cout << ops[i].ntag[kbin] << " || " << ops[i].n[kbin] << " || " << ops[i].effMC[kbin] << endl; //---debug
      }
    }
    epsdata_ip1 = ops[i].ntag[kbin]/ops[i].n[kbin];
    epsmc_ip1   = ops[i].effMC[kbin];
    //cout << epsmc_ip1 << endl; //---debug
    if(epsmc_ip1 == 0.)
      epsmc_ip1   = epsdata_ip1/ops[i].sf[kbin];
    else {
      cout << "WARNING !!! >>> you are using MC efficiencies provided in input files in " << __FILE__ << endl;
      if (epsmc_ip1 != epsdata_ip1/ops[i].sf[kbin])
	cout << "provided MC efficiency and the computed one -- ntag/(n*sf) are not consistent !! => you have to make a choice for consistency !!" << endl;
    }
    sf_ip1      = ops[i].sf[kbin];
    v           = pow(ops[i].sig_n[kbin],2);// at eff = 1, sig_ntag = sig_n
    v          -= pow(ops[i].sig_ntag[kbin],2);
    ntot        = ops[i].n[kbin];
    //cout << "end of i==0" << endl; //---debug
  } 
  else if (i==(int)ops.size()) 
  {
    epsdata_i   = ops[i-1].ntag[kbin]/ops[i-1].n[kbin];
    epsmc_i = ops[i-1].effMC[kbin];
    if(epsmc_i == 0.)
      epsmc_i     = epsdata_i/ops[i-1].sf[kbin];
    else {
      cout << "WARNING !!! >>> you are using MC efficiencies provided in input files in " << __FILE__ << endl;
      if (epsmc_i != epsdata_i/ops[i-1].sf[kbin])
	cout << "provided MC efficiency and the computed one -- ntag/(n*sf) are not consistent !! => you have to make a choice for consistency !!" << endl;
    }
    sf_i        = ops[i-1].sf[kbin];
    epsdata_ip1 = 0;
    epsmc_ip1   = 0;
    sf_ip1      = 1;
    v           = pow(ops[i-1].sig_ntag[kbin],2);// eff = 0, sig_ntag = 0
    ntot        = ops[i-1].n[kbin];
  }
  else
  {
    epsdata_i   = ops[i-1].ntag[kbin]/ops[i-1].n[kbin];
    epsmc_i = ops[i-1].effMC[kbin];
    if(epsmc_i == 0.)
      epsmc_i     = epsdata_i/ops[i-1].sf[kbin];
    else {
      cout << "WARNING !!! >>> you are using MC efficiencies provided in input files in " << __FILE__ << endl;
      if (epsmc_i != epsdata_i/ops[i-1].sf[kbin])
	cout << "provided MC efficiency and the computed one -- ntag/(n*sf) are not consistent !! => you have to make a choice for consistency !!" << endl;
    }
    sf_i        = ops[i-1].sf[kbin];
    epsdata_ip1 = ops[i].ntag[kbin]/ops[i].n[kbin];
    epsmc_ip1   = ops[i].effMC[kbin];
    if(epsmc_ip1 == 0.)
      epsmc_ip1   = epsdata_ip1/ops[i].sf[kbin];
    else {
      cout << "WARNING !!! >>> you are using MC efficiencies provided in input files in " << __FILE__ << endl;
      if (epsmc_ip1 != epsdata_ip1/ops[i].sf[kbin])
	cout << "provided MC efficiency and the computed one -- ntag/(n*sf) are not consistent !! => you have to make a choice for consistency !!" << endl;
    }
    sf_ip1      = ops[i].sf[kbin];
    v           = pow(ops[i-1].sig_ntag[kbin],2)-pow(ops[i].sig_ntag[kbin],2);
    ntot        = ops[i].n[kbin];
  }

  //cout << "end of conditional loop" << endl; //---debug

  pdt = epsdata_i-epsdata_ip1;
  pmc = epsmc_i-epsmc_ip1;
  sf = (sf_i*epsmc_i-sf_ip1*epsmc_ip1)/(epsmc_i-epsmc_ip1);
  //cout << "SF: " << sf << endl;
  //cout << "sf_i: " << sf_i << endl;
  //cout << "sf_ip1: " << sf_ip1 << endl;
  //cout << "epsmc_i: " << epsmc_i << endl;
  //cout << "epsmc_ip1: " << epsmc_ip1 << endl;

  //if(fabs(pdt/pmc-sf)>0.001)
  //cout << "sf not matching " << endl;

  //cout << "bin " << i << ", pmc: " << pmc << " || v: " << v << endl; //---debug
  //cout << lremove_extra << endl; //---debug

  if (lremove_extra) {
    for (int j=0; j<(int)ops.size(); j++) {
      for (int k=0; k<(int)ops[j].sf.size(); k++) {
        ops[j].sf[k] *= ops[j].extfact[k];
        //	ops[j].sf[k] *= ops[j].extratio[k];
        //	cout << ops[j].extfact[k] << endl;
        //	cout << ops[j].extratio[k] << endl;
        //	cout << "fact " << ops[j].extfact[k]*ops[j].extratio[k] << endl;
      }
    }
  }

  binstat bin;
  bin.pdt  = pdt;
  bin.pmc  = pmc;
  bin.sf   = sf;
  bin.v    = v;
  bin.ntot = ntot;
  
  return bin;
}

#endif
