import ROOT
import json


configfile = 'working_points.json'

data  = json.load(open(configfile,'r'))

for jetcol in data:
	for tagger in data[jetcol]:
		fc = data[jetcol][tagger]['fc']
		for wp in ['FixedCutBEff_'+x for x in ['60','70','77','85']]:
			print tagger, jetcol, wp, data[jetcol][tagger][wp], fc