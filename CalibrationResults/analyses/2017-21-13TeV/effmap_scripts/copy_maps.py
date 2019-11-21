import ROOT
import os
import collections

ROOT.xAOD.Init().ignore()

from ROOT import *

CDIfile = ROOT.TFile('cdi_eff_maps_Sep2019.root','read')
outfile = ROOT.TFile('cdi_eff_maps_Sep2019_new.root','recreate')

only_wp = ['CTag_Tight','CTag_Loose']


copies = {
'AntiKt4EMTopoJets_BTagging201810' : ['AntiKt4EMTopoJets_BTagging201810','AntiKt4EMPFlowJets_BTagging201903','AntiKt4EMPFlowJets_BTagging201810']
}


for tagger in [key.GetName() for key in  CDIfile.GetListOfKeys()]:
	
	tagdir = CDIfile.Get(tagger)

	jetCols = tagdir.GetListOfKeys()

	for jetCol in [key.GetName() for key in jetCols]:

		jetcoldir = tagdir.Get(jetCol)

		for workingPoint in [key.GetName() for key in jetcoldir.GetListOfKeys()]:

			if not workingPoint in only_wp:
				continue

			wpdir = jetcoldir.Get(workingPoint)

			for flav in [key.GetName() for key in wpdir.GetListOfKeys()]:
				flavdir = wpdir.Get(flav)

				for obj in flavdir.GetListOfKeys():
					if 'Eff' in obj.GetName():
						
						object_name = obj.GetName()

						obj = flavdir.Get(obj.GetName())
						hist = obj.GetValue('result')
						comment = obj.getComment()
						hadronisation = str(obj.getHadronisation())
						restrictRange = obj.isRangeRestricted()
						interpolate = obj.isInterpolated()
						
						jetcollist = [jetCol]
						if jetCol in copies:
							jetcollist = copies[jetCol]

						for jetCol_i in jetcollist:

							cnt = Analysis.CalibrationDataHistogramContainer(object_name)
							cnt.setResult(hist)
							cnt.setComment(comment)
							cnt.restrictToRange(restrictRange)
							cnt.setInterpolated(interpolate)
							cnt.setHadronisation(hadronisation)

							isRef = False

							if 'CalibrationBinned' in  obj.GetName():
								isRef = True

							Analysis.addContainer(cnt, outfile, tagger, jetCol_i, workingPoint, flav, object_name, isRef)


