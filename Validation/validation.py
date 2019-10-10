# Script to perform the validation of the CDI from the ROOT file
# author: marko.stamenkovic@cern.ch

# Import section

import os, sys
import ROOT
import argparse
import collections

# Path
MYROOT = os.getenv('MYROOT')
OUTPUT =  MYROOT + '/Validation/output/'

# Load atlasstyle
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasStyle.C')
ROOT.gROOT.ProcessLine('.L atlasstyle/AtlasLabels.C')

ROOT.SetAtlasStyle()


# ROOTCORE scripts loading in order to use custom CDI classes (CalibrationDataInterface,...)
#rootCore_import_result = ROOT.gROOT.Macro('$ROOTCOREDIR/scripts/load_packages.C')
#if rootCore_import_result != 0 and rootCore_import_result!=1:
#    print "Couldn't import RootCore packages"
ROOT.xAOD.Init().ignore()
from ROOT.Analysis import CalibrationDataHistogramContainer

# Argument parser
parser = argparse.ArgumentParser()
<<<<<<< HEAD
parser.add_argument('--reference', help='Reference CDI file to be compared too (default = latest officially released CDI file)', default = '2017-21-13TeV-MC16-CDI-2018-10-19_v1.root')
parser.add_argument('--input', help='Input CDI file to be compared (default = comb_CDI/CalibrationResults/2017-21-13TeV-MC16-CDI_smooth.root', default = '2017-21-13TeV-MC16-CDI_poly2_smoothing_0.4.root')
parser.add_argument('--CDI', nargs='*', default=['CustomCDI','October2018'] ,help='CDIs to be compared (example: May2018, June2018, October2018,...)' )
=======
parser.add_argument('--CDI', nargs='*', default=['June2018','October2018'] ,help='CDIs to be compared (example: May2018, June2018, October2018,...)' )
>>>>>>> b822a489b18a757615e9d769abac178c1751d4c8
parser.add_argument('--tagger', nargs='*',default=['MV2c10'], help='Tagger to be analysed (default = [MV2c10, DL1])')
parser.add_argument('--jets', nargs='*', default=['AntiKt4EMTopoJets'])
parser.add_argument('--wp', nargs='*', default=['FixedCutBEff_60'])
parser.add_argument('--flavour', nargs='*', default=['B'])
parser.add_argument('--SF', nargs='*', default=['default_SF'])
parser.add_argument('--object', nargs='*', default=['result'])
parser.add_argument('--extrapolation', action = 'store_true')
parser.add_argument('--batch', action = 'store_true')
args = parser.parse_args()

# Global variables

if args.batch:
    ROOT.gROOT.SetBatch(ROOT.kTRUE)


from utils import cvmfs_path, local_path, CDI_files
plot_path = os.getenv('MYROOT') + '/output/'
linewidth = 3

# Label class definition
class Label():
    def __init__(self,tagger, jet, wp, flavour, lumi):
        self.tagger = tagger
        self.jet = jet
        self.wp = wp.replace('FixedCutBEff_','')
        self.wp = self.wp.replace('HybBEff_','')
        self.flavour = flavour.lower()
        self.lumi = lumi

# CDI parser

def GetKeyNames(self, path = "", key = ""):
    if path:
        self.cd(path)
    return [ key.GetName() for key in ROOT.gDirectory.GetListOfKeys()]

def GetKeyObject(self, path = "", key = ""):
    if path:
        self.cd(path)
    return ROOT.gDirectory.Get(key)

def GetAllKeys(self, path = ""):
    keys = self.GetKeyNames(path)
    ret = {}
    for key in keys:
        obj = self.GetKeyObject(path,key)
        obj.Add(ROOT.TObjString('Name'),ROOT.TObjString(key))
        ret[key] = obj
    return ret

ROOT.TFile.GetKeyNames = GetKeyNames
ROOT.TFile.GetKeyObject = GetKeyObject
ROOT.TFile.GetAllKeys = GetAllKeys

## Overload [] operator for CalibrationDataHistogramContainer

def getitem(self,key):
    return self.GetValue(key)

ROOT.TMap.__getitem__ = getitem
ROOT.Analysis.CalibrationDataHistogramContainer.__getitem__ = getitem

## Fetch all possible paths (except efficiency maps) - Tagger / JetCollection / Working Point / JetFlavour / SF

def complete_path(cdi, path = ''):
    new_path = []
    key_names = cdi.GetKeyNames(path)
    for key in key_names:
        new_path.append(path + '/' + key)
    return new_path

# SetMaximum between multiple histograms
def set_extrema(hist, up = 1.2, down = 0.95):
    maxi = 0
    mini = 100
    for h in hist:
        if args.extrapolation:
            last_bin = h.FindLastBinAbove()
            maxi = max(maxi,h.GetMaximum()+h.GetBinError(last_bin))
            mini = min(mini,h.GetMinimum()-h.GetBinError(last_bin))
        else:
            maxi = max(maxi,h.GetMaximum()+h.GetBinError(h.GetMaximumBin()))
            mini = min(mini,h.GetMinimum()-h.GetBinError(h.GetMinimumBin()))
    maxi = up * maxi
    mini = down * mini
    for h in hist:
        h.SetMaximum(maxi)
        h.SetMinimum(mini)
        #h.GetYaxis().SetRangeUser(mini,maxi)

def set_extrema_ratio(hist, up = 1.2, down = 0.95):
    maxi = 0
    mini = 100
    for h in hist:
        maxi = max(maxi,h.GetMaximum())
        mini = min(mini,h.GetMinimum())
    maxi = up * maxi
    mini = down * mini
    for h in hist:
        h.GetYaxis().SetRangeUser(mini,maxi)


def set_plots_for_ratio(hists):
    nbins = 1000
    max_x = 1000
    for h in hists:
        nbins = min(nbins, h.GetNbinsX())
        max_x = min(max_x, h.GetXaxis().GetXmax())
    for h in hists:
        h.GetXaxis().Set(nbins,0,max_x)


def set_xaxis_extrema(hist):
    max_x = 1000
    min_x = 1000
    for h in hist:
<<<<<<< HEAD
        max_x = max(max_x, h.GetXaxis().GetXmax())
        min_x = min(min_x, h.GetXaxis().GetXmin())
=======
        max_x = (min(max_x, h.GetXaxis().GetXmax()))
        min_x = (min(min_x, h.GetXaxis().GetXmin()))
>>>>>>> b822a489b18a757615e9d769abac178c1751d4c8
    for h in hist:
        h.GetXaxis().SetRangeUser(min_x,max_x)

def canvas(name):
    c = ROOT.TCanvas(name,"",800,600)
    p1 = ROOT.TPad("c_1","",0,0,1,0.3)
    p2 = ROOT.TPad("c_2","", 0,0.3,1,1)
    p1.Draw()
    p2.Draw()
    p1.SetBottomMargin(0.3)
    p1.SetTopMargin(0.05)
    p1.SetRightMargin(0.05)
#    p1.SetGridx()
    p2.SetTopMargin(0.05)
    p2.SetBottomMargin(0.02)
    p2.SetRightMargin(0.05)
#    p2.SetGridx()

    return c, p1, p2

def set_hist(name,hist2D):
    hist = hist2D.ProjectionY(name)
    hist.SetStats(0)
    hist.SetLineColor(CDI_files[name][1])
    hist.SetLineWidth(2)
    return hist

def draw(ref,dev):
    # Project on pT assuming eta stays constant
    ref_1D = ref.ProjectionY('ref')
    dev_1D = dev.ProjectionY('dev')
    # No stats
    ref_1D.SetStats(0)
    dev_1D.SetStats(0)
    # Set colors and maximum
    ref_1D.SetLineColor(ROOT.kAzure + 1)
    dev_1D.SetLineColor(ROOT.kGreen + 2)

    ref_1D.SetLineWidth(2)
    dev_1D.SetLineWidth(2)
    set_extrema(ref_1D, dev_1D)
    set_xaxis_extrema(ref_1D,dev_1D)
    #if not args.extrapolation:
    #    set_plots_for_ratio(ref_1D, dev_1D)

    legend = ROOT.TLegend(0.7,0.7,0.9,0.9)
    legend.AddEntry(ref_1D, 'Reference')
    legend.AddEntry(dev_1D, 'Developpement')

    return ref_1D, dev_1D, legend

def open_files(filenames):
    ret = collections.OrderedDict({})
    for f in filenames:
        name = CDI_files[f][0]
        if name == '2017-21-13TeV-MC16-CDI_smooth.root':
            path = local_path
        else:
            path = cvmfs_path 
        print path + name
        ret[f] = (ROOT.TFile(path + name, 'READ' ))
    return ret

def get_histograms(files, path_to_object, object_name, object_key,label):
    ret = collections.OrderedDict({})
    for key,value in files.items():
        obj = value.GetKeyObject(path_to_object,object_name)        
        hist = get_1D_hist(get_naming(key,path_to_object,object_name, object_key), obj[object_key])
        hist_name = hist.GetName()
        if type(hist) != ROOT.TH1D:
            hist = ROOT.TH2F()
        if object_key == 'result':
            syst = get_1D_hist(get_naming(key,path_to_object,object_name, 'systematics'), obj['systematics'])
            extrap =  get_1D_hist(get_naming(key,path_to_object,object_name, 'extrapolation'), obj['extrapolation'])
            hist = merge_result_syst(hist,syst,extrap).Clone(hist_name)
        hist.SetDirectory(0)
        hist.SetLineColor(CDI_files[key][1])
        hist.label = label
        ret[key] = hist
    set_extrema(ret.values())
#    if not args.extrapolation:
#        set_plots_for_ratio(ret.values())
    #set_xaxis_extrema(ret.values())
    return ret

def get_naming(year, path, object_name, object_key):
    return year + '_' + path.replace('/','_') + object_name + '_' + object_key

def savename(path, object_name, object_key):
    ret = path + object_name + '/' + object_key
    if args.extrapolation:
        ret += '_extrapolation'
    return ret


def set_legend(hists):
    legend = ROOT.TLegend(0.7,0.7,0.90,0.90)
    legend.SetFillColor(0)
    legend.SetLineWidth(0)
    legend.SetTextSize(0.042)
    legend.SetBorderSize(1)
    legend.SetLineColor(ROOT.kWhite)
    for key, value in hists.items():
        legend.AddEntry(value, key)
    return legend

def get_1D_hist(name,hist):
    if type(hist) == ROOT.TH2F :
        h_1D = hist.ProjectionY(name)
        set_hist_plot(h_1D)
        return h_1D
    else:
        return set_hist_plot(ROOT.TH1D())

def set_hist_plot(hist):
    hist.SetStats(0)
    hist.SetTitleOffset(0.1)
    hist.SetLineWidth(linewidth)
    hist.GetXaxis().SetLabelOffset(999)
    hist.GetXaxis().SetLabelSize(0)
    hist.GetYaxis().SetLabelSize(0.05)
    hist.GetYaxis().SetLabelOffset(0.001)
    hist.GetYaxis().SetTitleOffset(1.0)
    hist.GetYaxis().SetTitleSize(0.05)
    hist.SetTitle('')
    hist.GetXaxis().SetTitle('')

def find_reference(hists):
    for ref in CDI_files:
        for key in hists: 
            if key == ref:
                return key
        
def set_ratio_hist(h_ratio, ref_name):
    h_ratio.SetTitle('')
    h_ratio.SetLineWidth(linewidth)
    h_ratio.GetXaxis().SetTitleSize(0.11)
    h_ratio.GetXaxis().SetTitleOffset(1.35)
    h_ratio.GetXaxis().SetLabelSize(0.11)
    h_ratio.GetXaxis().SetLabelOffset(0.03)
    h_ratio.GetYaxis().SetTitleSize(0.11)
    h_ratio.GetYaxis().SetTitleOffset(0.35)
    h_ratio.GetYaxis().SetLabelSize(0.11)
    h_ratio.GetYaxis().SetLabelOffset(0.001)
    h_ratio.GetYaxis().SetMaxDigits(1)
    h_ratio.GetXaxis().SetTitle("jet p_{T} [GeV]")
    ylabel = 'CDI / %s'%ref_name.replace('2018','')
    if len(args.CDI) == 2:
        ind_0 = CDI_files.keys().index(args.CDI[0])
        ind_1 = CDI_files.keys().index(args.CDI[1])
        if ind_0 > ind_1:
            lab = args.CDI[0]
        else:
            lab = args.CDI[1]
        ylabel = '%s / %s'%(lab.replace('2018',''),ref_name.replace('2018',''))
    h_ratio.GetYaxis().SetTitle(ylabel)


def get_ratio_plot(hists):
    ref_name = find_reference(hists)
    ref_hist = hists[ref_name]
    ret = collections.OrderedDict({})
    for key, value in hists.items():
        if key != ref_name:
            h_ratio = value.Clone(value.GetName() + '_ratio')
            if h_ratio.GetXaxis().GetXmax() != ref_hist.GetXaxis().GetXmax() or h_ratio.GetNbinsX() != ref_hist.GetNbinsX():
                for i in range(h_ratio.GetNbinsX()):
                    x_value = h_ratio.GetXaxis().GetBinCenter(i)
                    ref_index = ref_hist.FindBin(x_value)
                    if ref_hist.GetBinContent(ref_index) != 0:
                        new_value = h_ratio.GetBinContent(i) / ref_hist.GetBinContent(ref_index)
                        if h_ratio.GetBinContent(i) > 0. and ref_hist.GetBinContent(ref_index) > 0: 
                            new_error = new_value * ROOT.TMath.Sqrt( (h_ratio.GetBinError(i)/h_ratio.GetBinContent(i))**2 + (ref_hist.GetBinError(ref_index)/ref_hist.GetBinContent(ref_index))**2)
                        else: new_error = 0. 
                    else:
                        new_value = 0
                        new_error = 0
                    h_ratio.SetBinContent(i,new_value)
                    h_ratio.SetBinError(i,new_error)
            else:
                h_ratio.Divide(ref_hist)
            h_ratio.SetLineColor(CDI_files[key][1])
            set_ratio_hist(h_ratio, ref_name)
            h_ratio.SetDirectory(0)
            ret[key] = h_ratio
    set_extrema_ratio(ret.values(), up = 1.05, down = 0.95)
    #set_xaxis_extrema(ret)
    return ret

def run_comparison(inputs,path_to_object, object_name, obj, label):
    files = open_files(inputs)
    hists = get_histograms(files, path_to_object, object_name, obj, label)
    legend = set_legend(hists)
    ratio_hists = get_ratio_plot(hists)
    return hists, ratio_hists, legend
    
def get_flavour(path):
    if '/B/' in path:
        return 'b-jets calibration'
    elif '/C' in path:
        return 'c-jets calibration'
    elif '/T/' in path:
        return 'tau-jets calibration'
    else:
        return 'light-jets calibration'

def draw_label(label):
    ROOT.ATLASLabel(0.2,0.88, "Internal")
    ROOT.myText(0.2,0.82,1,"#sqrt{s}= 13 TeV, 36 fb^{-1}")
    ROOT.myText(0.2,0.76,1,"{0}, {1}-jets, {2}% Single Cut OP".format(label.tagger, label.flavour,label.wp))
    ROOT.myText(0.2,0.70,1,"%s"%label.jet)

def draw_comparison(save,name,c,p1,p2,legend,hists,hists_syst,hists_ratio, hists_ratio_syst,line):
    opt = 'hist'
    opt_ratio = 'hist'
    i = 0
    p2.cd()
    hist_title = get_flavour(save)
    for key,value in hists.items():
        if i == 0:
            draw_opt = opt
            i = i + 1
            minimum = value.GetXaxis().GetXmin()
            maximum = value.GetXaxis().GetXmax()
            value.SetTitle(hist_title)
            value.GetYaxis().SetTitle(name)
        else:
            draw_opt = opt + ' same'
        value.Draw(draw_opt)
        
        draw_label(value.label)
        if 'result' in value.GetName():
            value.GetYaxis().SetTitle('b-tagging efficiency SF')
            syst = ROOT.TH1D(value.Clone(value.GetName()+'_sys'))
            syst.SetDirectory(0)
            syst.SetFillColorAlpha(CDI_files[key][1],CDI_files[key][3])
            syst.SetFillStyle(CDI_files[key][2])
            syst.Draw('e2 same')
            hists_syst[key] = syst
            value.Draw('hist same')
    if 'result' in value.GetName():
        line.SetX1(minimum)
        line.SetX2(maximum)
        line.SetY1(1)
        line.SetY2(1)
        line.SetLineWidth(2)
        line.SetLineColor(ROOT.kBlack)
        line.SetLineStyle(2)
        line.Draw()
        

    legend.Draw()
    p2.RedrawAxis()

    p1.cd()
    i = 0
    for key_ratio,value_ratio in hists_ratio.items():
        if i == 0:
            draw_opt_ratio = opt_ratio
            i = i + 1
            minimum = value_ratio.GetXaxis().GetXmin()
            maximum = value_ratio.GetXaxis().GetXmax()
            value_ratio.GetYaxis().SetRangeUser(0.3,1.7)
            value_ratio.GetYaxis().SetNdivisions(3,6,0,ROOT.kTRUE)
        else:
            draw_opt_ratio = opt_ratio + ' same'
        value_ratio.Draw(draw_opt_ratio)
        if 'result' in value_ratio.GetName():
            syst_ratio = ROOT.TH1D(value_ratio.Clone(value_ratio.GetName()+'_sys'))
            syst_ratio.SetDirectory(0)
            syst_ratio.SetFillColorAlpha(CDI_files[key_ratio][1],CDI_files[key][3])
            syst_ratio.SetFillStyle(3001)
            syst_ratio.Draw('e2 same')
            hists_ratio_syst[key_ratio] = syst_ratio
        value_ratio.Draw('hist same')

    line.SetX1(minimum)
    line.SetX2(maximum)
    line.SetY1(1)
    line.SetY2(1)
    line.SetLineWidth(2)
    line.SetLineColor(ROOT.kBlack)
    line.SetLineStyle(2)
    line.Draw()
    save_path , f = os.path.split(save)
    if not os.path.isdir(plot_path + save_path):
        os.makedirs(plot_path + save_path)
    print(plot_path + save_path)
    suffix = "_".join(args.CDI)
    c.Print(plot_path + save_path + '/' + save.replace('/','_') + '_' + suffix + '.png')

def merge_result_syst(sf, syst, extrap):
    if args.extrapolation == True:
        ret = extrap.Clone('ret')
        last_sf = sf.GetBinContent(sf.FindLastBinAbove(-1))
        last_syst = syst.GetBinContent(syst.FindLastBinAbove(-1))
        for i in xrange(1, ret.GetNbinsX() + 1):
            scale_factor = sf.GetBinContent(i)
            if scale_factor == 0.:
                scale_factor = last_sf
            ftag_syst = syst.GetBinContent(i)
            if ftag_syst == 0.:
                ftag_syst = last_syst
            extrap_syst = extrap.GetBinContent(i)
            total_error = ROOT.TMath.Sqrt(ftag_syst * ftag_syst + extrap_syst * extrap_syst)
            ret.SetBinContent(i, scale_factor)
            ret.SetBinError(i,total_error)
    else:
        ret = sf.Clone('ret')
        for i in xrange(1, ret.GetNbinsX() + 1):
            ftag_syst = syst.GetBinContent(i)
            ret.SetBinError(i,ftag_syst)
    return ret



'''
    for i in xrange(1,sf.GetNbinsX() +1):
        sf.SetBinError(i,syst.GetBinContent(i))
    last_sf_index = sf.FindLastBinAbove(-1)
    last_sf = sf.GetBinContent(last_sf_index)
    last_syst = sf.GetBinError(last_sf_index)
    last_syst_square = last_syst * last_syst
    for j in xrange(1,extrap.GetNbinsX() + 1):
        extrap_err = extrap.GetBinError(j)
        error = ROOT.TMath.Sqrt(last_syst_square + extrap_err * extrap_err)
        sf.SetBinContent(last_sf_index + j, last_sf)
        sf.SetBinError(last_sf_index + j, error)
'''    


def run(save,CDIs,path,obj,name, label = None):
    hists, ratio_hists, legend = run_comparison(CDIs, path, obj, name, label)
    can, p1, p2 = canvas(save.replace('/','_'))
    line = ROOT.TLine() 
    hists_syst = {}
    hists_ratio_syst = {}
    draw_comparison(save,name,can,p1,p2,legend,hists,hists_syst ,ratio_hists,hists_ratio_syst, line)
    return can, p1, p2, legend, hists,hists_syst,ratio_hists, hists_ratio_syst, line

def initialise(CDIs):
    ret = {}
    for tagger in args.tagger:
        for jet in args.jets:
            for wp in args.wp:
                for flavour in args.flavour:
                    label = Label(tagger,jet,wp,flavour,'')
                    path = tagger + '/' + jet + '/' + wp + '/' + flavour + '/'
                    for sf in args.SF:
                        for obj in args.object:
                            if obj == 'all':
                                ROOT.gROOT.SetBatch(ROOT.kTRUE)
                                objects = get_all_objects(CDIs, path,sf)              
                                for el in objects:
                                    print el
                                    save_name = savename(path,sf,el)
                                    ret[save_name] = [path,sf,el,label]
                            else:
                                save_name = savename(path,sf,obj)
                                ret[save_name] = [path,sf,obj, label]
    return ret

def get_all_objects(CDIs,path, container):
    ret = []
    for key in CDIs:
        value = CDI_files[key]
<<<<<<< HEAD
        if value == '2017-21-13TeV-MC16-CDI_poly2_smoothing_0.4.root':
            path = local_path
=======
        if value == '2017-21-13TeV-MC16-CDI_smooth.root':
            path_f = local_path
>>>>>>> b822a489b18a757615e9d769abac178c1751d4c8
        else:
            path_f = cvmfs_path
        f = ROOT.TFile(path_f + value[0],'READ')
        obj = f.GetKeyObject(path,container)
        ls = [ x.GetName() for x in obj ]
        ret += ls

    return list(set(ret))

if __name__ == '__main__':

    # Run 
    config = initialise(args.CDI) 
    print config
    for key, value in config.items():
        path = value[0]
        obj = value[1]
        name = value[2]
        label = value[3]
        try: 
            results = run(key,args.CDI,path,obj,name, label)
        except AttributeError:
            continue
