#
# Smooth the CDI file
#

from comboFitCommands import dumpCommandResult
import comboGlobals

import shutil

def make_smooth (sfobj, name, order, smoothingB, smoothingC, smoothingL, ptbins):

    comboGlobals.Commands += [smooth(sfobj, name, order, smoothingB, smoothingC, smoothingL, ptbins)]

class smooth:
    # Setup the CDI command, remember everything.
    def __init__(self, sfinfo, name, order, smoothingB, smoothingC, smoothingL, ptbins):
        self._sf = sfinfo
        self._name = name
        self._order = order
        self._smoothingB = smoothingB
        self._smoothingC = smoothingC
        self._smoothingL = smoothingL
        self._ptbins = ptbins

    def Execute(self, html, configInfo):
        fList = self._sf.ResolveToFiles(html)

        inputFile = "%s-%s.root" % (configInfo.name, self._name)
        cmdLog = "%s-%s-cmd-log.txt" % (configInfo.name, self._name)
        cmdLogCopy = "%s-%s-cmd-copy-log.txt" % (configInfo.name, self._name)
        cmdCopyOut = "%s-%s-defaults-sf.txt" % (configInfo.name, self._name)

        print >> html, "<p>Smoothing the CDI file</p>"
        print >> html, "Command line: RUN_SMOOTHING %s %s %s %s %s %s" % (inputFile, self._order, self._smoothingB, self._smoothingC, self._smoothingL, self._ptbins)
        errcode = dumpCommandResult(html, "source ../PostProcessingTools/scripts/RUN_SMOOTHING.sh %s %s %s %s %s %s" % \
                                   (inputFile, self._order, self._smoothingB, self._smoothingC, self._smoothingL, self._ptbins), store=cmdLog)
        if errcode == 0:
            output = inputFile[:-5]+"_order_"+self._order+"_smoothingB_"+self._smoothingB+"_smoothingC_"+self._smoothingC+"_smoothingL_"+self._smoothingL+"_ptbins_"+self._ptbins+".root"
            shutil.move (output, inputFile[:-5]+"_smooth.root")

