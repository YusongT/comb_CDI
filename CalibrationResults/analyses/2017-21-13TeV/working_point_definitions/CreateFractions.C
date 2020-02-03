#include "TFile.h"
#include "TVector.h"
#include "TDirectory.h"
#include <vector>

void CreateFractions(TString infile, TString taggerName, TString JetCol,
 TString workingPoint, float fraction){

  TFile *ouf  = TFile::Open(infile ,"update");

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


     std::cout << "making vector "  << std::endl;
     TVector fractionVector(1);
     std::cout << "made vector"  << std::endl;

         fractionVector[0] = fraction;

         std::cout << "wrote fraction : " << std::endl;
         fractionVector.Print();

         std::cout << "writing to file" << std::endl;

         opdir->WriteTObject( &fractionVector, "fraction" );

         std::cout << "wrote to file" << std::endl;

  ouf->Close();
  return;
}