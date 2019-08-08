
import re, glob
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--input', default = '../CalibrationResults/analyses/2017-21-13TeV/bjets/ttbar_pdf/btag_ttbarPDF_mc16ad_v2.0_21-2-53_MV2c10_FixedCutBEff_70.txt')
args = parser.parse_args()

analysis = 'Analysis\((.+?),(.+?),(.+?),(.+?),(.+?)\)'
bins =r"bin\((.+?),(.+?)\) \{ (.+) \}"
syst = r"sys\((.+?),(.+?)\)"
cent_val = r"central_value\((.+?),(.+?)\)"
metadata1 = r"meta_data_s \((.+?),(.+?)\)"
ptav = r"meta_data \((.+?),(.+?)\)"

def process_text(text):
    ret = ' '.join(text.split())
    ret = ret.replace('bin','\nbin')
    #ret = ret.replace('meta','\nmeta')
    #ret = ret.replace('central', '\ncentral')
    return ret


if __name__ == '__main__':
        
    in_file = glob.glob(args.input)
   
    for el in in_file:
        with open(el,'r') as f:
            text = process_text(f.read())
            
        match_analysis = re.findall(analysis,text)
        match_metadata = re.findall(metadata1, text)
        match_bins = re.findall(bins,text)
        match_cv = re.findall(cent_val,text)
        match_pt = re.findall(ptav, text)

        match_sys = {}
        for i in range(0,len(match_bins)):
            m =  match_bins[i][2]
            match_sys[i] = re.findall(syst,m)

            
        
#        for name in range(0,len(match_sys[1])):
#            output = open('test_'+match_sys[1][name][0]+'.txt','w+')
#            output.write("Analysis(%s,%s,%s,%s,%s){\n"%(match_analysis[0][0],match_analysis[0][1],match_analysis[0][2],match_analysis[0][3],match_analysis[0][4]))
#            output.write("\n\tmeta_data_s (%s,%s)"%(match_metadata[0][0],match_metadata[0][1]))
#            output.write("\n\tmeta_data_s (%s,%s)\n"%(match_metadata[1][0],match_metadata[1][1]))
#
#for i in range(0,len(match_bins)):
#                output.write("\n\tbin(%s,%s)\n\t{\n"%(match_bins[i][0],match_bins[i][1]))
#                output.write("\t\tcentral_value(%s,%s)\n"%(match_cv[i][0],match_cv[i][1]))
#                output.write("\t\tmeta_data(%s,%s)\n"%(match_pt[i][0],match_pt[i][1]))

#                for j in range(0,name+1):
#                    output.write("\t\tsys(%s,%s)\n"%(match_sys[i][j][0],match_sys[i][j][1]))
                
#                output.write("\n\t}")
                    
                    
                
#            output.write("\n}")
#            output.close()
