import ROOT
import os

ROOT.gROOT.ProcessLine('.L CreateCuts.C')
ROOT.gROOT.ProcessLine('.L CreateFractions.C')


filename = 'BTag_WP_Sep2019.root'

if os.path.exists(filename):
	os.system('rm '+filename)

inputfile = open('working_points.txt','r')

for line in inputfile.readlines():
	line = line.split()
	tagger = line[0]
	jetCol = line[1]
	wpname = line[2]
	cut = float(line[3])
	print line
	frac = float(line[4])
	ROOT.CreateCuts(filename, tagger, jetCol, wpname, cut)
	ROOT.CreateFractions(filename, tagger, jetCol, wpname, frac)


