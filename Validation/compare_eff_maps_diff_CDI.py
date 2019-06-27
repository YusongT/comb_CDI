#Important: In order to run this script you need to have set up some (Ath)Analysis* environment such that xAOD.Init() works...
#Script to compare the efficiency maps of different CDI's
#Brian Moser (brian.moser@cern.ch) on behalf of the ATLAS Collaboration
# Marko Stamenkovic (marko.stamenkovic@cern.ch)
from utils import CDI_files, cvmfs_path, local_path
import ROOT
import os, sys
import argparse

#some general stuff
ROOT.gStyle.SetOptStat(0)
ROOT.gStyle.SetPaintTextFormat("2.3f")
ROOT.xAOD.Init().ignore()

from ROOT.Analysis import CalibrationDataHistogramContainer

#Useful functions (maybe put them in a extra file?)
#create a defaull legend
def create_default_legend(x1,y1,x2,y2):
    leg = ROOT.TLegend(x1,y1,x2,y2)
    leg.SetFillColor(0)
    leg.SetLineWidth(0)
    leg.SetTextSize(0.042)
    leg.SetBorderSize(1)
    leg.SetLineColor(ROOT.kWhite)
    return leg

#plot the cdi histograms
def plot_histogram(h):
    c = ROOT.TCanvas("c_"+h.GetName())
    c.SetLogx()
    c.SetRightMargin(0.15)
    c.SetBottomMargin(0.15)
    c.SetLeftMargin(0.15)
    c.SetTopMargin(0.1)
    h.GetXaxis().SetTitle("jet p_{T} [GeV]")
    h.GetYaxis().SetTitle("jet |#eta|")
    h.SetTitle('')
    h.GetZaxis().SetRangeUser(h.GetBinContent(h.GetMinimumBin())*0.8, h.GetBinContent(h.GetMaximumBin())*1.2)
    if h.GetNbinsY() > 1:
        h.Draw("colz")
    else:
        h.Draw("colz text45")
    return c

#get the histograms from the CDI
def get_histogram(f, tagger, jetcoll, wp, flav, dsid, binning):
    d = f.Get(tagger+"/"+jetcoll+"/FixedCutBEff_"+wp+"/"+flav+"/"+dsid+"_"+binning)
    h = d.GetValue('result')
    return h

#divide two 2D histograms with possibly different binning
def divide_2d_histos(h1, h2): #h1/h2
    h3 = h1.Clone()
    h3.Reset()
    h3.SetName(h1.GetName()+"_ratio")
    for i in xrange(1, h1.GetNbinsX()+1):
        for j in xrange(1, h1.GetNbinsY()+1):
            bin_nr = h3.GetBin(i, j)
            h1_cont = h1.GetBinContent(bin_nr)
            h2_bin_nr = h2.GetBin(h2.GetXaxis().FindBin(h1.GetXaxis().GetBinCenter(i)), h2.GetYaxis().FindBin(h1.GetYaxis().GetBinCenter(j)))
            h2_cont = h2.GetBinContent(h2_bin_nr)
            if h2_cont > 1e-10:
                h3.SetBinContent(bin_nr, h1_cont*1.0/h2_cont)
    h3.SetContour(100)
    return h3

#create projection plots (this only works if both have the same y-axis binning)
def create_projections(h_dev, h_ref, outdir, tagger, jetcoll, wp, flav, dsid, binning):
    if h_dev.GetNbinsY() != h_ref.GetNbinsY():
        print "y-axis binning does not agree for "+h_dev.GetName()+" and "+h_ref.GetName()+", cannot create the projection plots"
        return
    else:
        print h_dev.GetNbinsY()
        for i in xrange(1, h_dev.GetNbinsY()+1):
            print "wentin"
            h_1d_tmp_ref = h_ref.ProjectionX(h_ref.GetName()+"_refP_"+str(i),i,i)
            h_1d_tmp_dev = h_dev.ProjectionX(h_dev.GetName()+"_devP_"+str(i),i,i)
            ctmp = ROOT.TCanvas("C_"+h_dev.GetName()+"_projection_"+str(i))
            ctmp.SetLogx()
            ctmp.SetBottomMargin(0.15)
            ctmp.SetLeftMargin(0.15)
            h_1d_tmp_dev.GetXaxis().SetTitle("jet p_{T} [GeV]")
            h_1d_tmp_dev.GetYaxis().SetTitle("efficiency for "+wp+" % WP")
            h_1d_tmp_dev.SetLineWidth(2)
            h_1d_tmp_ref.SetLineWidth(2)
            h_1d_tmp_dev.GetXaxis().SetLabelFont(42)
            h_1d_tmp_dev.GetXaxis().SetTitleFont(42)
            h_1d_tmp_dev.GetXaxis().SetLabelSize(0.04)
            h_1d_tmp_dev.GetXaxis().SetTitleSize(0.04)
            h_1d_tmp_ref.GetXaxis().SetLabelFont(42)
            h_1d_tmp_ref.GetXaxis().SetTitleFont(42)
            h_1d_tmp_ref.GetXaxis().SetLabelSize(0.04)
            h_1d_tmp_ref.GetXaxis().SetTitleSize(0.04)

            h_1d_tmp_dev.GetYaxis().SetLabelFont(42)
            h_1d_tmp_dev.GetYaxis().SetTitleFont(42)
            h_1d_tmp_dev.GetYaxis().SetLabelSize(0.04)
            h_1d_tmp_dev.GetYaxis().SetTitleSize(0.04)
            h_1d_tmp_ref.GetYaxis().SetLabelFont(42)
            h_1d_tmp_ref.GetYaxis().SetTitleFont(42)
            h_1d_tmp_ref.GetYaxis().SetLabelSize(0.04)
            h_1d_tmp_ref.GetYaxis().SetTitleSize(0.04)

            h_1d_tmp_dev.SetTitle('')
            h_1d_tmp_ref.SetTitle('')

            minimum = h_1d_tmp_dev.GetMinimum() if h_1d_tmp_dev.GetMinimum() < h_1d_tmp_ref.GetMinimum() else h_1d_tmp_ref.GetMinimum()
            maximum = h_1d_tmp_dev.GetMaximum() if h_1d_tmp_dev.GetMaximum() > h_1d_tmp_ref.GetMaximum() else h_1d_tmp_ref.GetMaximum()
            
            h_1d_tmp_dev.GetYaxis().SetRangeUser(minimum*0.9, maximum*1.3)

            h_1d_tmp_ref.SetLineColor(ROOT.kBlue)
            h_1d_tmp_dev.SetLineColor(ROOT.kRed)
            h_1d_tmp_dev.Draw("hist")
            h_1d_tmp_ref.Draw("hist same")

            leg = create_default_legend(0.75,0.75,0.85,0.85)
            leg.AddEntry(h_1d_tmp_dev,"%s"%results.path_dev,"l")
            leg.AddEntry(h_1d_tmp_ref,"%s"%results.path_ref,"l")
            leg.Draw()

            l = ROOT.TLatex()
            l.SetNDC()
            l.SetTextSize(0.042)
            l.SetTextFont(42)
            l.DrawLatex(0.18,0.85,"CDI Efficiency Projections")
            l.DrawLatex(0.18,0.80,jetcoll)
            l.DrawLatex(0.18,0.75,tagger+", "+wp+"% WP, "+flav+", "+dsid)
            lower = h_ref.GetYaxis().GetBinLowEdge(i)
            upper = h_ref.GetYaxis().GetBinUpEdge(i)
            l.DrawLatex(0.18,0.70,"%.1f < |#eta| < %.1f" % (lower, upper) )

            ctmp.SaveAs(outdir+"/C_Projection_"+str(i)+"_"+tagger+"_"+jetcoll+"_"+wp+"_"+flav+"_"+dsid+"_"+binning+".png")


#argparse
parser = argparse.ArgumentParser(description='Script to compare different efficiency maps from CDIs')
parser.add_argument('--dev', nargs='?', const='', type=str, help ='path to dev CDI', dest='path_dev', default = 'June2018')
parser.add_argument('--ref', nargs='?', const='', type=str, help ='path to ref CDI', dest='path_ref', default = 'October2018')
parser.add_argument('--batch', action = 'store_true')
results = parser.parse_args()

if results.batch:
    ROOT.gROOT.SetBatch(ROOT.kTRUE)

# Global variables
if results.path_dev == 'CustomCDI':
    path = local_path
else:
    path = cvmfs_path

f_dev = ROOT.TFile(path + CDI_files[results.path_dev][0],"read")

if results.path_ref == 'CustomCDI':
    path = local_path
else:
    path = cvmfs_path
f_ref = ROOT.TFile(path + CDI_files[results.path_ref][0],"read")

#files to compare

#different settings for which all to compare
v_tagger = ["MV2c10","DL1"]
v_jetcoll = ["AntiKt4EMTopoJets","AntiKt2PV0TrackJets", "AntiKtVR30Rmax4Rmin02TrackJets", "AntiKt4EMPFlowJets"]
v_wp = ["60", "70", "77", "85"]
v_flav = ["B", "C", "Light"]
v_dsid = ["410470","410250","default", "410501", "410558", "410464", "361020", "364443", "410000", "426131"]
v_binning = ["CalibrationBinned_Eff", "Eff"]

#create the output folder if not yet there
outdir = "output/eff_maps"
if not os.path.exists(outdir):
    os.makedirs(outdir)

ltx = ROOT.TLatex()
ltx.SetNDC()

for tagger in v_tagger:
    for jetcoll in v_jetcoll:
        for wp in v_wp:
            for flav in v_flav:
                for dsid in v_dsid:
                    for binning in v_binning:
                        try:
                            h_ref = get_histogram(f_ref, tagger, jetcoll, wp, flav, dsid, binning)
                        except AttributeError:
                            if dsid == '410470':
                                h_ref = get_histogram(f_ref, tagger, jetcoll, wp, flav, '410501', binning)
                            else:
                                print "Not found %s in ref!"%dsid
                                continue
                        try:
                            h_dev = get_histogram(f_dev, tagger, jetcoll, wp, flav, dsid, binning)
                        except AttributeError:
                            if dsid == '410470':
                                h_dev = get_histogram(f_ref, tagger, jetcoll, wp, flav, '410501', binning)
                            else:
                                print "Not found %s in dev!"%dsid
                                continue
                       
                        h_rat = divide_2d_histos(h_dev, h_ref) #dev/ref
                        h_rat.SetName("h_"+tagger+"_"+jetcoll+"_FixedCutBEff_"+wp+"_"+flav+"_"+dsid+"_"+binning)
                        c = plot_histogram(h_rat)
                        ltx.SetTextSize(0.040)
                        ltx.SetTextFont(42)
                        ltx.DrawLatex(0.05,0.94, tagger+", "+wp+"% WP, "+dsid+", "+jetcoll+", "+flav)
                        ltx.DrawLatex(0.05,0.05, "Ratio dev %s over ref %s"%(results.path_dev, results.path_ref))
                        c.SaveAs(outdir+"/C_2DMaps_"+tagger+"_"+jetcoll+"_"+wp+"_"+flav+"_"+dsid+"_"+binning+".png")
                        create_projections(h_dev, h_ref, outdir, tagger, jetcoll, wp, flav, dsid, binning)
                        
