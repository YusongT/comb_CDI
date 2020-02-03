#include <string>
#include <vector>
#include <iostream>

#include "PostProcessingTools/SmoothingUtils.h"

int main (int argc, const char *argv[]) {
  std::vector<std::string> args;

  for (int i = 0; i < argc; ++i) args.emplace_back(argv[i]);

  if (args.size() < 2) {
    std::cerr << "This program needs the location of the input CDI file as \
it's first parameter. Aborting!" << std::endl;
    return 1;
  }

  auto   number_of_bins = 100;
  std::string container = ".*_SF",
              bNPset = "5,3,2",
              cNPset = "4,4,3",
              lightNPset = "12,5,4";  
  float bwB = 0.5,
    bwC = 0.5,
    bwL = 0.5;
  size_t kernel_order   = 0;
  bool   sB             = true,
         sC             = true,
         sLight         = true,
         sPFlow         = true,
    sEMTopo        = true,
    sTrack         = true;
  
  std::cout << "Running " << args[0] << " ..." << std::endl;

  if (args.size() >= 3) container = args[2];

  if (args.size() >= 4) number_of_bins = std::stoi(args[3]);

  if (args.size() >= 5) bwB = std::stof(args[4]);

  if (args.size() >= 6) bwC = std::stof(args[5]);

  if (args.size() >= 7) bwL = std::stof(args[6]);

  if (args.size() >= 8) kernel_order = std::stoi(args[7]);

  if (args.size() >= 9) sB = args[8] == "true";

  if (args.size() >= 10) bNPset = args[9];

  if (args.size() >= 11) sC = args[10] == "true";

  if (args.size() >= 12) cNPset = args[11];

  if (args.size() >= 13) sLight = args[12] == "true";

  if (args.size() >= 14) lightNPset = args[13];

  if (args.size() >= 15) sPFlow = args[14] == "true";
  
  if (args.size() >= 16) sEMTopo = args[15] == "true";

  if (args.size() >= 17) sTrack = args[16] == "true";


  std::cout << "with the following parameters:" << std::endl;
  std::cout << "\tInput file - " << args[1] << std::endl;
  std::cout << "\tNumber of smoothed bins - " << number_of_bins << std::endl;
  std::cout << "\tBandwidth for b-jets: " << bwB << std::endl;
  std::cout << "\tBandwidth for c-jets : " << bwC << std::endl;
  std::cout << "\tBandwidth for light-jets: " << bwL << std::endl;
  std::cout << "\tKernel order - " << kernel_order << std::endl;

  if (sB) std::cout << "\twill smooth b-jet scale factors" << std::endl;

  if (sC) std::cout << "\twill smooth c-jet scale factors" << std::endl;

  if (sLight) std::cout << "\twill smooth light-jet scale factors" << std::endl;

  if (sPFlow) std::cout << "\twill smooth PFlow jet scale factors" << std::endl;

  if (sEMTopo) std::cout << "\twill smooth EMTopo jet scale factors" << std::endl;

  if (sTrack) std::cout << "\t will smooth TrackJets scale factors" << std::endl;

  std::vector<int> bNPvec, cNPvec, lightNPvec;
  std::vector<std::string> tokens;
  tokens.push_back("");
  for (char c : bNPset) {
    if (c == ',') {
      tokens.push_back("");
      continue;
    }
    tokens.back().push_back(c);
  }
  for (auto &s : tokens) bNPvec.emplace_back(std::stoi(s));
  tokens.clear();
  tokens.push_back("");
  for (char c : cNPset) {
    if (c == ',') {
      tokens.push_back("");
      continue;
    }
    tokens.back().push_back(c);
  }
  for (auto &s : tokens) cNPvec.emplace_back(std::stoi(s));
  tokens.clear();
  tokens.push_back("");
  for (char c : lightNPset) {
    if (c == ',') {
      tokens.push_back("");
      continue;
    }
    tokens.back().push_back(c);
  }
  for (auto &s : tokens) lightNPvec.emplace_back(std::stoi(s));
  tokens.clear();

  Analysis::smoothCalibrations(args[1], container.c_str(), bNPvec, cNPvec, lightNPvec, number_of_bins, bwB, bwC, bwL, kernel_order, sB, sC, sLight, sPFlow, sEMTopo, sTrack);

  return 0;
} // main
