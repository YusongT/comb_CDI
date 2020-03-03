# Script to validate pseudo-continuous calibrations directly from the b-tagging official software

# import section
import ROOT
import os
import ctypes

# load atlas style
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasLabels.C')

ROOT.SetAtlasStyle()

# setup xAOD
ROOT.xAOD.Init().ignore()

# store
store = ROOT.xAOD.TStore()

# global variables
flavours = {'B' : 5,
            'C' : 4,
            'Light' : 0,
            'T' : 14,}

pt_binning = { 'B' : [25,35,50,72.5,97.5,125,157.5,212.5,325],
               'C' : [30,52.5,102.5,195],
               'Light' : [35,75,125,225],
               'T' : [30,52.5,102.5,195], 
        }

eos_plots = os.getenv('MYROOT') + '/output/Continuous/'
if not os.path.exists(eos_plots):
    os.makedirs(eos_plots)

def get_name(tagger,jet,wp,flavour):
    return '%s_%s_%s_%s'%(tagger,jet,wp,flavour)

# main
if __name__ == '__main__':

    # config 
    tagger = 'DL1'
    jet = 'AntiKt4EMTopoJets_BTagging201810'
    wp = 'FixedCutBEff_70'
    flavour = 'B'
    effmap = '410470'

    name = get_name(tagger,jet,wp,flavour)

    # cdi
    cdi = '../CalibrationResults/2017-21-13TeV-MC16-CDI_smooth.root'

    # b-tagging tool
    btagtool = ROOT.BTaggingEfficiencyTool('tool')
    btagtool.setProperty('ScaleFactorFileName',cdi)
    btagtool.setProperty("TaggerName", tagger)   
    btagtool.setProperty("OperatingPoint", wp)
    btagtool.setProperty("JetAuthor", jet)
    btagtool.setProperty('Efficiency'+flavour+'Calibrations',effmap)
    #btagtool.setProperty('ScaleFactorBCalibration',flavour)

    btagtool.initialize()

    # dummy jet
    jet_vars = ROOT.Analysis.CalibrationDataVariables()
    jet_vars.jetPt = 200e3 # GeV
    jet_vars.jetEta = 0.5
    jet_vars.jetTagWeight = 1

    h_size = len(pt_binning[flavour])
    hist = ROOT.TH1F('hist','hist',h_size, 0, h_size)

    sf = ctypes.c_float()
    sf_up_var = ctypes.c_float()

    for i in range(h_size):
        pt = pt_binning[flavour][i]
        jet_vars.jetPt = pt * 1e3


        btagtool.getScaleFactor(flavours[flavour],jet_vars,sf)

        error = 0.

        for el in btagtool.affectingSystematics():
            up_var = ROOT.CP.SystematicSet()
            if '_1up' in el.name():
                print el.name()
                up_var.insert(el)
            btagtool.applySystematicVariation(up_var)
            btagtool.getScaleFactor(flavours[flavour],jet_vars,sf_up_var)
            error += ROOT.TMath.Sqrt((sf.value - sf_up_var.value)**2)

        print "Pt: %.2f Scale factor: %.2f +- %.2f"%(pt,float(sf.value), float(error))
        hist.SetBinContent(i+1, float(sf.value))
        hist.SetBinError(i+1,float(error))
        hist.GetXaxis().SetBinLabel(i+1, '%2.f GeV'%pt)
   
    c = ROOT.TCanvas()
    hist.Draw('hist e')
    


    c.Print(eos_plots + name + '.pdf')









