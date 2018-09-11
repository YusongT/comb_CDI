# Script to convert AntiKt4EMTopoJets to AntiKt2PV0TrackJets, AntiKtVR30Rmax4Rmin02TrackJets, AntiKt4EMPFlowJets by applying custom modifications to each files

import glob, os.path
import re
# Define extensions to be added to the name

extended = ['pflowjets', 'trackjets', 'VRtrackjets', 'RNNIP', 'RNNIP_SMT']

# CaloJetsExtrap
FT_EFF_CaloJet_Extrap = {'bottom' : '5%', 'charm' : '20%', 'light' : '40%'}
binning = { 'bottom' : ['bin(20<pt<30,0<abseta<2.5)','bin(10<pt<30,0<abseta<2.5)'],  
            'charm'  : ['bin(25<pt<40,0<abseta<2.5)', 'bin(20<pt<40,0<abseta<2.5)'],
            'light'  : ['bin(20<pt', 'bin(10<pt'],
        }
# Function to find the flavour wihtin the analysis
def findFlavour(inputString):
    ret = ''
    if 'bottom' in inputString:
        ret = 'bottom'
    elif 'charm' in inputString:
        ret = 'charm'
    elif 'light' in inputString:
        ret = 'light'
    return ret

def findCutEff(inputString):
    ret = ''
    if 'FixedCutBEff' in inputString:
        ret = 'Fixed'
    elif 'HybBEff' in inputString:
        ret = 'Hybrid'
    return ret

def findTagger(inputString):
    ret = ''
    if 'MV2c10' in inputString or 'mv2c10' in inputString:
        ret = 'MV2c10'
    elif 'DL1' in inputString or 'dl1' in inputString:
        ret = 'DL1'
    return ret

def doVRtrackjets(inputString):
    flav = findFlavour(inputString)
    cuteff = findCutEff(inputString)
    tagger = findTagger(inputString)

    ret = True
    if flav == 'bottom' and cuteff == 'Fixed' and tagger == 'MV2c10':
        ret = False
    return ret

# Custom modifications to the files written using replace()
# All the modification should be defined here
# Special attention is required while modifying the files, e.g. be sure that the occurence is unique or specify more patterns

def applyCBinningToTopoJet(inputString):
    flav = findFlavour(inputString)
    if flav == 'charm' :               # If binning bin(25<pt<40) replace by bin(20<pt<40)
        output = inputString.replace(binning['charm'][0],binning['charm'][1])
    else:
        output = inputString  # Keep topojets the same for b and l jets
    return output


def applyPFlowJets(inputString):
    output = inputString.replace('AntiKt4EMTopoJets','AntiKt4EMPFlowJets')
    return output

def applyTrackJets(inputString):
    flav = findFlavour(inputString)
    output = inputString.replace('AntiKt4EMTopoJets','AntiKt2PV0TrackJets')
    # change first binning from 20 to 10
    output = output.replace(binning[flav][0],binning[flav][1]) 
    # Add sys(FT_EFF_CaloJet_extrap,5%) after central_value
    CaloJetExtrap = "sys(FT_EFF_CaloJet_extrap,%s)"%FT_EFF_CaloJet_Extrap[flav]
    expressions = list(set(re.findall('central\_value\(\d+\.?\d*\%?,\d+\.?\d*\%?\)',inputString))) # set used to make sure replace is unique
    for exp in expressions:
        output = output.replace(exp,exp + '\n\t\t' + CaloJetExtrap) 
    return output

def applyVRTrackJets(inputString):
    flav = findFlavour(inputString)
    output = inputString.replace('AntiKt4EMTopoJets','AntiKtVR30Rmax4Rmin02TrackJets')
    output = output.replace(binning[flav][0],binning[flav][1])
    # Add sys(FT_EFF_CaloJet_extrap,5%) after central_value
    CaloJetExtrap = 'sys(FT_EFF_CaloJet_extrap,%s)'%FT_EFF_CaloJet_Extrap[flav]
    expressions = list(set(re.findall('central\_value\(\d+\.?\d*\%?,\d+\.?\d*\%?\)',inputString))) # set used to make sure replace is unique
    for exp in expressions:
        output = output.replace(exp,exp + '\n\t\t' + CaloJetExtrap) 
    return output

def applyRNNAlgo(inputString):
    if 'MV2c10,' in inputString and 'AntiKt4EMTopoJets' in inputString:
        output = inputString.replace('MV2c10','MV2r')
        return output
    elif 'DL1,' in inputString and 'AntiKt4EMTopoJets' in inputString:
        output = inputString.replace('DL1','DL1r')
        return output
    else:
        return inputString

def applyRNNSMTAlgo(inputString):
    if 'MV2c10,' in inputString and 'AntiKt4EMTopoJets' in inputString:
        output = inputString.replace('MV2c10','MV2rmu')
        return output
    elif 'DL1,' in inputString and 'AntiKt4EMTopoJets' in inputString:
        output = inputString.replace('DL1','DL1rmu')
        return output
    else:
        return inputString

# Compute cross-checks

def crosscheck(inputString, reference):
    ret = True
    truth = open(reference,'r').read()
    if truth == inputString:
        print "OK: reference %s matches input string"%reference
        ret = True
    else:
        print "Test failed for reference %s"%reference
        truthList = truth.split('\n')
        inputList = inputString.split('\n')
        print "Testing the length of non-matching files: %d reference, %d input, match:"%(len(truthList),len(inputList)),len(truthList)==len(inputList)
        print "Testing line by line (avoid artifacts, e.g. white space or end of file backline)"
        for i in range(0,len(inputList)):
            if truthList[i] != inputList[i]:
                print "Truth:",truthList[i]
                print "Conversion:",inputList[i]
                ret = False
        print "Result of line by line testing, match : ",ret
    return ret

def checkAll(pflowjets,trackjets,VRtrackjets):
    passedTest = 0
    print "Testing the routines to convert TopoJets inputs to PFlowsJets, TrackJets and VRTrackJets"
    print "Testing PFlowJets:"
    if crosscheck(pflowjets,"pflowjets.txt"): 
        passedTest += 1
    if crosscheck(trackjets,'trackjets.txt'):
        passedTest += 1
    if crosscheck(VRtrackjets,'VRtrackjets.txt'):
        passedTest += 1
    print "Number of matching tests passed : %d / 3 "%passedTest

# Convert the files

for f in glob.glob("bjets/*/*.txt"): # Fetch all the files in the directory
    if not any(extension in f for extension in extended): # Read only the TopoJets we base our conversion on

        nameTopoJets = f
        namePFlowJets = f.replace('.txt','_' + 'pflowjets'  + '.txt')
        nameTrackJets = f.replace('.txt','_' + 'trackjets'  + '.txt')
        nameVRTrackJets = f.replace('.txt','_' + 'VRtrackjets' + '.txt')
        nameRNNAlgo    = f.replace('.txt','_' + 'RNNIP' + '.txt')
        nameRNNSMTAlgo = f.replace('.txt','_' + 'RNNIP_SMT' + '.txt')

        TopoJets = open(f,'r').read() 
        
        flav = findFlavour(TopoJets)
        TopoJets = applyCBinningToTopoJet(TopoJets)
        with open(nameTopoJets, 'w') as topo:
            topo.write(TopoJets)
            topo.close()

        print "Writing converted files"

        if not os.path.isfile(namePFlowJets):
            PFlowJets = applyPFlowJets(TopoJets) # Custom rules for different type of jets
            with open(namePFlowJets, 'w') as pflow:
                pflow.write(PFlowJets)
                pflow.close()
        if not os.path.isfile(nameTrackJets):
            TrackJets = applyTrackJets(TopoJets)
            with open(nameTrackJets, 'w') as tjets:
                tjets.write(TrackJets)
                tjets.close()
        if not os.path.isfile(nameVRTrackJets) and doVRtrackjets(TopoJets):
            VRTrackJets = applyVRTrackJets(TopoJets)
            with open(nameVRTrackJets, 'w') as vrjets:
                vrjets.write(VRTrackJets)
                vrjets.close()

        #if not os.path.isfile(nameRNNAlgo):
        #    if 'MV2c10' or 'DL1,' in TopoJets:
        #        RNNAlgo = applyRNNAlgo(TopoJets)
        #        with open(nameRNNAlgo, 'w') as rnnalgo:
        #            rnnalgo.write(RNNAlgo)
        #            rnnalgo.close()
        #if not os.path.isfile(nameRNNSMTAlgo):
        #    if 'MV2c10' or 'DL1,' in TopoJets:
        #        RNNSMTAlgo = applyRNNSMTAlgo(TopoJets)
        #        with open(nameRNNSMTAlgo, 'w') as rnnsmtalgo:
        #            rnnsmtalgo.write(RNNSMTAlgo)
        #            rnnsmtalgo.close()

        

