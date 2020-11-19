import os

def writeFile(outputPath, flavour, tagger, jetCollection, WP, binAverages):
    with open(outputPath+'/'+flavour+'_'+tagger+'_'+jetCollection+'_'+wp+'.txt','w') as output:
        for el in binAverages:
            output.write(str(el)+'\n')


globalPath = './pT-bin-averages'
if not os.path.exists(globalPath):
    os.mkdir(globalPath)


flavours = ['B']
taggers = ['DL1r']
jetCollections = ['AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903']
WPs = ['60', '70', '77', '85']

#bin averages for VR track b-jet calibration
B_VRtrack = [15.17354, 24.91662, 37.0139, 51.86766, 66.81229, 85.35478, 125.6959]

for wp in WPs:
    wp = 'FixedCutBEff_'+wp
    writeFile(globalPath, flavours[0], taggers[0], jetCollections[0], wp, B_VRtrack)
