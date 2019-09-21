from itertools import product

import ROOT
ROOT.xAOD.Init().ignore()

from ROOT import *

import sys
import numpy as np


outputfile = open('working_points.txt','wb')

infile = ROOT.TFile(sys.argv[1],'read')

for tagger in  infile.GetListOfKeys():
	tagger_dir = infile.Get(tagger.GetName())
	for jetcol in tagger_dir.GetListOfKeys():
		jetcol_dir = infile.Get(tagger.GetName()+'/'+jetcol.GetName())
		for wp in jetcol_dir.GetListOfKeys():
			#print wp.GetName()
			if 'HybBEff' in wp.GetName():
				continue
			cutval = infile.Get(tagger.GetName()+'/'+jetcol.GetName()+'/'+wp.GetName()+'/cutvalue')
			fraction = infile.Get(tagger.GetName()+'/'+jetcol.GetName()+'/'+wp.GetName()+'/fraction')

			fractionstring=''
			if fraction:
				# print 'f', np.around(fraction[0], decimals=3)
				fractionstring = '\t'+str(np.around(fraction[0], decimals=3))
			else:
				fractionstring =  '\t-1'
			#print np.around(cutval[0], decimals=9)

			outputfile.write(tagger.GetName()+'\t'+jetcol.GetName()+'\t'+wp.GetName()+'\t'+str(np.around(cutval[0], decimals=9))+fractionstring+'\n')


outputfile.close()
