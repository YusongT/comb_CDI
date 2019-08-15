#
# Smooth the CDI file
#

from comboFitCommands import dumpCommandResult
import comboGlobals

import shutil

def make_smooth (sfobj, name, order, smoothing_B,smoothing_C,smoothing_Light, ptbins):

    comboGlobals.Commands += [smooth(sfobj, name, order, smoothing_B, smoothing_C, smoothing_Light, ptbins)]

class smooth:
    # Setup the CDI command, remember everything.
    def __init__(self, sfinfo, name, order, smoothing_B, smoothing_C, smoothing_Light, ptbins):
        self._sf = sfinfo
        self._name = name
        self._order = order
        self._smoothing_B = smoothing_B
        self._smoothing_C = smoothing_C
        self._smoothing_Light = smoothing_Light
        self._ptbins = ptbins

    def Execute(self, html, configInfo):
        fList = self._sf.ResolveToFiles(html)

        inputFile = "%s-%s.root" % (configInfo.name, self._name)
        cmdLog = "%s-%s-cmd-log.txt" % (configInfo.name, self._name)
        cmdLogCopy = "%s-%s-cmd-copy-log.txt" % (configInfo.name, self._name)
        cmdCopyOut = "%s-%s-defaults-sf.txt" % (configInfo.name, self._name)

        print >> html, "<p>Smoothing the CDI file</p>"
        print >> html, "Command line: RUN_SMOOTHING %s %s %s %s" % (inputFile, self._order, self._smoothing_B, self._ptbins)
        errcode_B = dumpCommandResult(html, "source ../PostProcessingTools/scripts/RUN_SMOOTHING_B.sh %s %s %s %s" % \
                                   (inputFile, self._order, self._smoothing_B, self._ptbins), store=cmdLog)
        if errcode_B == 0:
            output_B = inputFile[:-5]+"_order_"+self._order+"_smoothing_"+self._smoothing_B+"_ptbins_"+self._ptbins+".root"
            print output_B, inputFile[:-5]
            shutil.move(output_B, inputFile[:-5]+"_smooth_B.root")
            
        errcode_C = dumpCommandResult(html, "source ../PostProcessingTools/scripts/RUN_SMOOTHING_C.sh %s %s %s %s" % \
                                          (inputFile, self._order, self._smoothing_C, self._ptbins), store=cmdLog)
        
        if errcode_C == 0:
            output_C = inputFile[:-5]+"_order_"+self._order+"_smoothing_"+self._smoothing_C+"_ptbins_"+self._ptbins+".root"
            print output_C
            shutil.move(output_C, inputFile[:-5]+"_smooth_C.root")
            
            #if errcode_C == 0:
            #    output_C = inputFile[:-5]+"_order_"+self._order+"_smoothing_"+self._smoothing_C+"_ptbins_"+self._ptbins+".root" 
            #    output_C_smooth = shutil.move (output_C, inputFile[:-5]+"_smooth.root")
                
            #    errcode_Light = dumpCommandResult(html, "source ../PostProcessingTools/scripts/RUN_SMOOTHING_LIGHT.sh %s %s %s %s" % \
            #                                          (output_C_smooth, self._order, self._smoothing_Light, self._ptbins), store=cmdLog)
                
            #    if errcode_Light == 0:
            #        output_Light = inputFile[:-5]+"_order_"+self._order+"_smoothing_"+self._smoothing_Light+"_ptbins_"+self._ptbins+".root"
            #        shutil.move(output_Light, inputFile[:-5]+"_smooth.root")
                    
