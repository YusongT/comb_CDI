# Script to plot the validation using b-tag tool
# Script to plot MC/MC comparisons

import ROOT, os

ROOT.gROOT.ProcessLine(".L atlasstyle/AtlasStyle.C")
ROOT.gROOT.ProcessLine(".L atlasstyle/AtlasLabels.C")
ROOT.SetAtlasStyle()

ROOT.gROOT.SetBatch(ROOT.kTRUE)

f_input = '/afs/cern.ch/work/m/mstamenk/private/CDI/CDI-October2020/fix-pipeline/comb_CDI/Validation/scale_factors_hists_pcbt.root'

eos_plots = '/eos/user/m/mstamenk/CDI-MCMC-October2020-pcbt-eta/'
if not os.path.exists(eos_plots):
    os.makedirs(eos_plots)


colors = {'01' : ROOT.kBlue + 1,
          '07' : ROOT.kRed + 1,
          '13' : ROOT.kGreen + 1,
          '19' : ROOT.kAzure + 1,
          '22' : ROOT.kGreen + 2,
          '25' : ROOT.kRed + +2,

        }

labels = {'410470' : 'PowhegPythia8',
          '410250' : 'Sherpa221',
          '410558' : 'PowhegHerwig7',
          '410464' : 'aMC@NLOPythia8',
          '421152' : 'Sherpa228',
          '411233' : 'PowhegHerwig713',
          '60' : 'tagWeight < 60%',
          '60_70' : '60% < tagWeight < 70%',
          '70_77' : '70% < tagWeight < 77%',
          '77_85' : '77% < tagWeight < 85%',
          '85_100' : '85% < tagWeight < 100%',
          '01': '#eta = 0.1',
          '07': '#eta = 0.7',
          '13': '#eta = 1.3',
          '19': '#eta = 1.9',
          '22': '#eta = 2.2',
          '25': '#eta = 2.5',
          'AntiKt4EMPFlowJets_BTagging201903' : 'AntiKt4EMPFlowJets',
          'AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903': 'AntiKtVR30Rmax4Rmin02TrackJets',
          'FixedCutBEff_60' : '60% efficiency OP',
          'FixedCutBEff_70' : '70% efficiency OP',
          'FixedCutBEff_77' : '77% efficiency OP',
          'FixedCutBEff_85' : '85% efficiency OP',
          'Continuous' : 'Continuous OP',
          'DL1r' : 'DL1r',
          'DL1' : 'DL1',
          'B' : 'b-jets',
          'C' : 'c-jets',
          'Light' : 'light-jets',
          'T' : '#tau-jets',
        }

f = ROOT.TFile(f_input)

def get_name(tagger,jet,wp,flavour,effmap,tagweight):
    return '%s_%s_%s_%s_%s_%s'%(tagger,jet,wp,flavour,effmap,tagweight)

def get_hist(f, tagger,jet,wp,flavour,effmap,eta,tagweight):
    h_name = get_name(tagger,jet,wp,flavour,effmap,tagweight)
    h_name += '_eta%s'%(str(eta).replace('.',''))
    h = f.Get(h_name)
    return h

def set_hists(legend,*hists):
    for h in hists:
        h.SetLineColor(colors[h.label])
        legend.AddEntry(h,labels[h.label],'f')
        h.SetStats(0)
        h.SetTitle('')
        h.SetMarkerSize(0)
        h.GetXaxis().SetLabelOffset(999)
        h.GetXaxis().SetLabelSize(0)
        h.GetYaxis().SetTitle('Efficiency scale factor')
        h.GetXaxis().SetRangeUser(20,500)

def set_ratio_hists(*hists):
    for h in hists:
        h.SetLineColor(colors[h.label])
        h.SetStats(0)
        h.SetTitle('')
        h.SetMarkerSize(0)
        h.GetXaxis().SetTitle('jet pT [GeV]')
        h.GetXaxis().SetTitleSize(0.11)
        h.GetXaxis().SetTitleOffset(1.35)
        h.GetXaxis().SetLabelSize(0.11)
        h.GetXaxis().SetLabelOffset(0.03)
        h.GetYaxis().SetTitleSize(0.11)
        h.GetYaxis().SetTitleOffset(0.6)
        h.GetYaxis().SetLabelSize(0.11)
        h.GetYaxis().SetLabelOffset(0.001)
        h.GetYaxis().SetMaxDigits(0)
        h.GetYaxis().SetNdivisions(4,8,0,ROOT.kTRUE)
        h.GetYaxis().SetTitle('MC/MC')
        h.GetXaxis().SetRangeUser(20,500)
        #h.GetYaxis().SetRangeUser(0.2,1.8)




def set_max(*hists):
    maxi = 0
    for h in hists:
        maxi = max(maxi,h.GetMaximum())
    for h in hists:
        h.SetMaximum(1.2*maxi)

def set_ratio_max(*hists):
    maxi = 0
    mini = 1000
    for h in hists:
        for i in range(1,h.GetNbinsX()):
            maxi = max(maxi,h.GetBinContent(i))
            mini = min(mini,h.GetBinContent(i))
    for h in hists:
        h.SetMaximum(1.01*maxi)
        h.SetMinimum(0.99*mini)



tagger = 'DL1r'
jet = 'AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903'
wp = 'FixedCutBEff_60'
flavour = 'B'
eta = 0.1

for tagger in ['DL1','DL1r']:
    #for jet in ['AntiKt4EMPFlowJets_BTagging201903','AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903']:
    for jet in ['AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903']:
        #for wp in ['FixedCutBEff_60','FixedCutBEff_70','FixedCutBEff_77','FixedCutBEff_85']:
        for wp in ['Continuous']:
            for tagweight in ['60','60_70','70_77','77_85','85_100']:
                for flavour in ['B','C','Light','T']:
                    #for eta in [0.1,0.4,0.7,1.0,1.3,1.6,1.9,2.2,2.5]:
                    for effmap in ['410470','410250','410558','410464','421152','411233']:

                        h_410470 = get_hist(f,tagger,jet,wp,flavour,effmap,0.1,tagweight)
                        h_410470.label = '01'

                        h_410250 = get_hist(f,tagger,jet,wp,flavour,effmap,0.7,tagweight)
                        h_410250.label = '07'

                        h_410558 = get_hist(f,tagger,jet,wp,flavour,effmap,1.3,tagweight)
                        h_410558.label = '13'

                        h_410464 = get_hist(f,tagger,jet,wp,flavour,effmap,1.9,tagweight)
                        h_410464.label = '19'

                        h_421152 = get_hist(f,tagger,jet,wp,flavour,effmap,2.2,tagweight)
                        h_421152.label = '22'

                        h_411233 = get_hist(f,tagger,jet,wp,flavour,effmap,2.5,tagweight)
                        h_411233.label = '25'

                        h_410250_mcmc = h_410470.Clone(h_410250.GetName() + 'mcmc')
                        h_410250_mcmc.Divide(h_410250)
                        h_410250_mcmc.label = '07'

                        h_410558_mcmc = h_410470.Clone(h_410558.GetName() + 'mcmc')
                        h_410558_mcmc.Divide(h_410558)
                        h_410558_mcmc.label = '13'

                        h_410464_mcmc = h_410470.Clone(h_410464.GetName() + 'mcmc')
                        h_410464_mcmc.Divide(h_410464)
                        h_410464_mcmc.label = '19'

                        h_421152_mcmc = h_410470.Clone(h_421152.GetName() + 'mcmc')
                        h_421152_mcmc.Divide(h_421152)
                        h_421152_mcmc.label = '22'

                        h_411233_mcmc = h_410470.Clone(h_411233.GetName() + 'mcmc')
                        h_411233_mcmc.Divide(h_411233)
                        h_411233_mcmc.label = '25'


                        legend = ROOT.TLegend(0.7,0.6,0.9,0.9)
                        legend.SetBorderSize(0)
                        set_hists(legend,h_410470,h_410250,h_410558, h_410464, h_421152,h_411233)
                        set_ratio_hists(h_410250_mcmc,h_410558_mcmc,h_410464_mcmc,h_421152_mcmc,h_411233_mcmc)
                        set_max(h_410470,h_410250,h_410464, h_411233, h_421152)
                        set_ratio_max(h_410250_mcmc,h_410558_mcmc,h_410464_mcmc, h_411233_mcmc, h_421152_mcmc)


                        c = ROOT.TCanvas()
                        #c.SetLogx()
                        p1 = ROOT.TPad("c_1","",0,0,1,0.3)
                        p2 = ROOT.TPad("c_2","", 0,0.3,1,1)
                        #p1.SetLogx()
                        p1.Draw()
                        #p2.SetLogx()
                        p2.Draw()
                        p1.SetBottomMargin(0.3)
                        p1.SetTopMargin(0.05)
                        p1.SetRightMargin(0.05)
                        p2.SetTopMargin(0.05)
                        p2.SetBottomMargin(0.02)
                        p2.SetRightMargin(0.05)


                        p2.cd()
                        h_410470.Draw('hist e')
                        h_410250.Draw('hist e same')
                        h_410558.Draw('hist e same')
                        h_410464.Draw('hist e same')
                        h_421152.Draw('hist e same')
                        h_411233.Draw('hist e same')
                        legend.Draw()
                        ROOT.ATLASLabel(0.2,0.86,"Internal",1)
                        ROOT.myText(0.2,0.78,1,'%s, %s, %s'%(labels[tagger],labels[jet],labels[flavour]))
                        ROOT.myText(0.2,0.70,1,'%s, %s ,%s'%(labels[wp],labels[tagweight],labels[effmap]))

                        p1.cd()
                        p1.SetGridy()
                        h_410250_mcmc.Draw('hist')
                        h_410558_mcmc.Draw('hist same')
                        h_410464_mcmc.Draw('hist same')
                        h_421152_mcmc.Draw('hist same')
                        h_411233_mcmc.Draw('hist same')
                        
                        h_name = get_name(tagger,jet,wp,flavour,effmap,tagweight)
                        c.Print(eos_plots + '/' + h_name + '.pdf')


