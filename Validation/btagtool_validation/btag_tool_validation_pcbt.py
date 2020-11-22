# Script to validate f-tag calibrations from effiiency tool
import ROOT,os, ctypes, argparse

# setup xAOD
ROOT.xAOD.Init().ignore()

# store
store = ROOT.xAOD.TStore()

# load atlas style
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasLabels.C')

ROOT.SetAtlasStyle()

# parser
parser = argparse.ArgumentParser()
parser.add_argument('--batch', action = 'store_true')
parser.add_argument('--newConfig', action = 'store_true')
args = parser.parse_args()

if args.batch:
    ROOT.gROOT.SetBatch(ROOT.kTRUE)

# global variables
flavours = {'B' : 5,
            'C' : 4,
            'Light' : 0,
            'T' : 15,
        }

tagweights = {'DL1r' : {'60' : 4.9, '60_70' : 3.6 , '70_77': 2.6 , '77_85' : 1.1, '85_100': 0.2 },
              'DL1' :  {'60' : 4.7, '60_70' : 3.4 , '70_77': 2.38 , '77_85' : 0.8, '85_100': 0.2 },
        }

eos_plots = '/eos/user/m/mstamenk/CDI-MCMC-October2020/'
if not os.path.exists(eos_plots):
    os.makedirs(eos_plots)

def get_name(tagger,jet,wp,flavour,effmap,jetTagWeight):
    return '%s_%s_%s_%s_%s_%s'%(tagger,jet,wp,flavour,effmap,jetTagWeight)

if __name__ == '__main__':
    tagger = 'DL1'
    jet = 'AntiKt4EMPFlowJets_BTagging201903'
    wp = 'FixedCutBEff_60'
    flavour = 'B'
    effmap = '410470'
    min_pt = 20e3


    out_file = 'scale_factors_hists_pcbt.root'
    out = ROOT.TFile(out_file,'recreate')

    cdi = '/afs/cern.ch/work/m/mstamenk/private/CDI/CDI-October2020/fix-pipeline/comb_CDI/CalibrationResults/2020-21-13TeV-MC16-CDI_smooth.root'

    for tagger in ['DL1','DL1r']:
        for jet in ['AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903']:#['AntiKt4EMPFlowJets_BTagging201903','AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903']:
            for wp in ['Continuous']:#['FixedCutBEff_60','FixedCutBEff_70','FixedCutBEff_77','FixedCutBEff_85']:
                for flavour in ['B','C','Light','T']:
                    for effmap in ['410470','410250','410464','410558','411233','421152']:
                        tool_name = '%s_%s_%s_%s'%(tagger,jet,flavour,effmap)
                        btagtool = ROOT.BTaggingEfficiencyTool(tool_name)
                        btagtool.setProperty('ScaleFactorFileName',cdi)
                        btagtool.setProperty("TaggerName", tagger)
                        btagtool.setProperty("OperatingPoint", wp)
                        btagtool.setProperty("JetAuthor", jet)
                        btagtool.setProperty("MinPt", min_pt)

                        btagtool.setProperty('Efficiency'+flavour+'Calibrations',effmap)

                        btagtool.initialize()

                        jet_vars = ROOT.Analysis.CalibrationDataVariables()
                        #pt = 20
                        #eta = 0.1

                        for eta in [0.1,0.4,0.7,1.0,1.3,1.6,1.9,2.2,2.5]:
                            for jetTagWeight_label in tagweights[tagger]:
                                print jetTagWeight_label
                        
                                h_name = get_name(tagger,jet,wp,flavour,effmap,jetTagWeight_label)
                                h_name += '_eta%s'%(str(eta).replace('.','')) 

                                bin_min = 20
                                bin_max = 1000
                                delta = 1
                                bins = int(bin_max-bin_min)/delta
                                h_nom = ROOT.TH1F(h_name,h_name,bins,bin_min,bin_max)

                                for i in range(1,h_nom.GetNbinsX()):
                                    pt = i*delta + bin_min

                                    jet_vars.jetPt = pt * 1e3
                                    jet_vars.jetEta = eta
                                    jet_vars.jetTagWeight = tagweights[tagger][jetTagWeight_label] 

                                    sf = ctypes.c_float()
                                    sf_up_var = ctypes.c_float()

                                    btagtool.getScaleFactor(flavours[flavour],jet_vars,sf)
                                    error = 0 
                                    for el in btagtool.affectingSystematics():
                                        up_var = ROOT.CP.SystematicSet()
                                        if '_1up' in el.name():
                                            up_var.insert(el)
                                        btagtool.applySystematicVariation(up_var)
                                        btagtool.getScaleFactor(flavours[flavour],jet_vars,sf_up_var)
                                        error += (sf.value - sf_up_var.value)**2
                                    error = ROOT.TMath.Sqrt(error)
                                    #print "Pt: %.2f eta: %.2f tagweight: %.2f Scale factor (nominal): %.4f +- %.4f"%(jet_vars.jetPt,jet_vars.jetEta, jet_vars.jetTagWeight,float(sf.value), float(error))
                                    h_nom.SetBinContent(i,sf.value)
                                    h_nom.SetBinError(i,error)


                                h_nom.SetLineColor(ROOT.kBlue + 1)
                                h_nom.SetMarkerSize(0)
                                h_nom.GetXaxis().SetRangeUser(bin_min, bin_max - delta)
                                h_nom.SetTitle(h_name)
                                h_nom.SetName(h_name)
                                out.cd()
                                h_nom.Write()
                                out.Write()


    out.Close()
    #c = ROOT.TCanvas()
    #h_nom.Draw('hist e')
    



