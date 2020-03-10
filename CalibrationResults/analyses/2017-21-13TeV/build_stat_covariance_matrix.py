#Script to build the stat. cov. matrices from the text inputs
import os, sys, glob, re, shutil

bins =r"bin\((.+),(.+)\) \{ (.+) \}"
centval =r"central_value\((.+?),(.+?)\)"
syst =r"sys\((.+?),(.+?)\)"
stat_np=r"_stat_np_\d+"
stat_np_c = r"c_stat_np_\d+"
analysis=r"Analysis\((.*?),(.*?),(.*?),(.*?),(.*?)\)"

def process_text(text):
    ret = ' '.join(text.split())
    ret = ret.replace('bin','\nbin')
    return ret


def build_stat_matrix(flavour=str(), inputs=str()):   
    if flavour == "B":
        text_input = inputs
        for filename in os.listdir(text_input):
            if filename.endswith('.txt'):
                with open(os.path.join(text_input, filename),'r') as input_file:
                    text = process_text(input_file.read())
                    
                match_analysis = re.findall(analysis,text)
                tagger = match_analysis[0][2]
                wp = match_analysis[0][3]
                jet = match_analysis[0][4]
                
                print "Building stat. cov. matrix for: ", flavour, tagger, jet, wp

                statNP_Matrix = []
            
                match_bins = re.findall(bins,text)
            
                for bin in range(len(match_bins)):
                    row = []
                    m = match_bins[bin][2]
                    stats = re.findall(syst,m)
                    central_value = re.findall(centval,m)
                    match_stat_np = re.findall(stat_np,str(stats))
                    
                    for i in range(0,len(stats)):
                        for j in range(0,len(match_stat_np)):
                            if ("_stat_np_"+str(j)) in stats[i][0]:
                                row.append(float(central_value[0][0])*(float(stats[i][1].replace('%',''))/100))
                                

                    statNP_Matrix.append(row)
            
                print_path = 'analyses/2017-21-13TeV/stat_covariance_matrices_'+flavour+'/'
                if not os.path.isdir(print_path):
                    os.makedirs(print_path)
                with open('analyses/2017-21-13TeV/stat_covariance_matrices_'+flavour+'/StatCovMatrix_'+tagger+'_'+jet+'_'+wp+'_'+flavour+'.txt','w') as output:
                    CovMatrix = []
                    for bini in range(len(statNP_Matrix)):
                        row = []
                        for binj in range(len(statNP_Matrix)):
                            sum_ij = 0
                            for k in range(len(match_stat_np)):
                                sum_ij += float(statNP_Matrix[bini][k])*float(statNP_Matrix[binj][k])
                            
                            row.append(sum_ij)
                            output.write('{0}\n'.format(sum_ij))
                        output.write('---\n')
                        CovMatrix.append(row)
                    
    if flavour == "Light":
        text_input = inputs
        
        for filename in os.listdir(text_input):
            if filename.endswith('.txt'):
                with open(os.path.join(text_input, filename),'r') as input_file:
                    text = process_text(input_file.read())
                    
                match_analysis = re.findall(analysis,text)
                tagger = match_analysis[0][2]
                wp = match_analysis[0][3]
                jet = match_analysis[0][4]

                print "Building stat. cov. matrix for: ", flavour, tagger, jet,wp
                
                central_vals = []
                central_vals_err = []
                statNP_Matrix = []
            
                match_bins = re.findall(bins,text)
                for bin in range(len(match_bins)):
                    row = []
                    m = match_bins[bin][2]
                    central_value = re.findall(centval,m)
                    central_vals.append(central_value[0][0])
                    central_vals_err.append(central_value[0][1])
                
                print_path = 'analyses/2017-21-13TeV/stat_covariance_matrices_'+flavour+'/'
                if not os.path.isdir(print_path):
                    os.makedirs(print_path)
                with open('analyses/2017-21-13TeV/stat_covariance_matrices_'+flavour+'/StatCovMatrix_'+tagger+'_'+jet+'_'+wp+'_'+flavour+'.txt','w') as output:
                    CovMatrix = []
                    for bini in range(4):
                        row = []
                        for binj in range(4):
                            if bini==binj:
                                sum_ij = (float(central_vals[bini])*(float(central_vals_err[bini].replace('%',''))/100))
                            else: 
                                sum_ij = 0
                    
                            row.append(sum_ij)
                            output.write('{0}\n'.format(sum_ij))
                        output.write('---\n')
                        CovMatrix.append(row)

    if flavour == "C":
        text_input = inputs
        for filename in os.listdir(text_input):
            if filename.endswith('.txt'):
                with open(os.path.join(text_input, filename),'r') as input_file:
                    text = process_text(input_file.read())

                match_analysis = re.findall(analysis,text)
                tagger = match_analysis[0][2]
                wp = match_analysis[0][3]
                jet = match_analysis[0][4]

                print "Building stat. cov. matrix for: ", flavour, tagger, jet, wp

                statNP_Matrix = []

                match_bins = re.findall(bins,text)

                for bin in range(len(match_bins)):
                    row = []
                    m = match_bins[bin][2]
                    stats = re.findall(syst,m)
                    central_value = re.findall(centval,m)
                    match_stat_np = re.findall(stat_np_c,str(stats))

                    for i in range(0,len(stats)):
                        for j in range(0,len(match_stat_np)):
                            if ("_stat_np_"+str(j)) in stats[i][0]:
                                row.append(float(central_value[0][0])*(float(stats[i][1].replace('%',''))/100))
                                

                    statNP_Matrix.append(row)

                print_path = 'analyses/2017-21-13TeV/stat_covariance_matrices_'+flavour+'/'
                if not os.path.isdir(print_path):
                    os.makedirs(print_path)
                with open('analyses/2017-21-13TeV/stat_covariance_matrices_'+flavour+'/StatCovMatrix_'+tagger+'_'+jet+'_'+wp+'_'+flavour+'.txt','w') as output:
                    CovMatrix = []
                    for bini in range(len(statNP_Matrix)):
                        row = []
                        for binj in range(len(statNP_Matrix)):
                            sum_ij = 0
                            for k in range(len(match_stat_np)):
                                sum_ij += float(statNP_Matrix[bini][k])*float(statNP_Matrix[binj][k])

                            row.append(sum_ij)
                            output.write('{0}\n'.format(sum_ij))
                        output.write('---\n')
                        CovMatrix.append(row)

if __name__ == '__main__':
    
    build_stat_matrix("B", "analyses/2017-21-13TeV/bjets/ttbar_pdf/")
    build_stat_matrix("C", "analyses/2017-21-13TeV/cjets/ttbarC/")
    build_stat_matrix("Light", "analyses/2017-21-13TeV/ljets/negative_tags/")
    
    print "Copying charm SF stat. covariance matrices over to tau SFs" 
    shutil.copytree("analyses/2017-21-13TeV/stat_covariance_matrices_C", "analyses/2017-21-13TeV/stat_covariance_matrices_T")

    for filename in os.listdir("analyses/2017-21-13TeV/stat_covariance_matrices_T"):
        if filename.endswith(".txt"):
            if filename.find("_C") > 0:
                os.rename(os.path.join("analyses/2017-21-13TeV/stat_covariance_matrices_T", filename), os.path.join("analyses/2017-21-13TeV/stat_covariance_matrices_T", filename.replace("_C", "_T")))
                
