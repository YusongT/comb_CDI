#include "TFile.h"
#include "TVector.h"
#include "TDirectory.h"
#include <vector>

void CreateCuts(TString infile, TString taggerName, TString JetCol,
 TString workingPoint, float cut1){

  TFile *ouf  = TFile::Open(infile ,"update");

  TString pathToWP = taggerName+"/"+JetCol+"/"+workingPoint;


    TDirectory *cdtof = ouf->GetDirectory(taggerName);
    if(!cdtof){
      cdtof = ouf->mkdir(taggerName);
      std::cout << "made dir  "<<  JetCol << std::endl;
    }


    TDirectory *coldir = cdtof->GetDirectory(JetCol);
    if(!coldir){
      coldir = cdtof->mkdir(JetCol);
      std::cout << "made dir  "<<  JetCol << std::endl;
    }


    TDirectory *opdir = coldir->GetDirectory(workingPoint);
    if(!opdir){
      opdir = coldir->mkdir(workingPoint);
      std::cout << "made dir  "<<  workingPoint << std::endl;
    }


     TVector cutval(1);
      cutval[0] = cut1;

         std::cout << "wrote cutvalues : " << std::endl;
         cutval.Print();

         std::cout << "writing to file" << std::endl;

         opdir->WriteTObject( &cutval, "cutvalue" );

         std::cout << "wrote to file" << std::endl;

  ouf->Close();
  return;
}