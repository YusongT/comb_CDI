# Script containing tests to be passed for the submission of Calibration text files from Calibration groups
# author: Marko Stamenkovic (marko.stamenkovic@cern.ch)

# Import section
from routines.submission import tagger, WP, algorithm, sample, flavour, loc, testfile
import re

def checkAnalysis(string):
    '''
    Test if Analysis is inside the text input
    '''
    if 'Analysis(' in string:
        test = True
        error = ''
    else:
        test = False
        error = '"Analysis()" not found in file, please check the spelling.'
    return (test, error)

def parseAnalysis(string):
    regexp = 'Analysis\((.*?)\,(.*?)\,(.*?)\,(.*?)\,(.*?)\)'
    match = re.findall(regexp,string)
    return match

def checkInList(string, ls):
    if string in ls:
        test = True
        error = ''
    else:
        test = False
        message = ', '.join(['%s']*len(ls))
        error = 'Error: %s not in '%string + message % tuple(ls)
    return (test, error)

def checkAnalysisArguments(string):
    match = parseAnalysis(string)
    tests = {}
    if not match:
        test = False
        err = 'Error: Impossible to parse the Analysis(,,,,) line:\n\tCorrect syntax: Analysis(sample, flavour, tagger, WP, algorithm)\n\t Example: Analysis(ttbar_PDF, bottom, MV2c10, FixedCutBEff_60, AntiKt4EMTopoJets)'
        tests['Error'] = [(test, err)]
    else:
        for index, m in enumerate(match):
            samp = m[0]
            testSample = checkInList(samp, sample)
            flav = m[1]
            testFlavour = checkInList(flav, flavour)
            tag = m[2]
            testTagger = checkInList(tag, tagger)
            wp = m[3]
            testWP = checkInList(wp, WP)
            alg = m[4]
            testAlgorithm = checkInList(alg, algorithm)
            tests['Analysis %d'%(index+1)] = [testSample, testFlavour, testTagger, testWP, testAlgorithm]
        return tests

def checkBrackets(string):
    leftBraces = string.count('{')
    rightBraces = string.count('}')
    leftBrackets = string.count('(')
    rightBrackets = string.count(')')
    tests = {}
    if leftBraces == rightBraces:
        testBraces = (True,'')
    else:
        testBraces = (False, 'Error: non closing braces! "{": %d, "}": %d'%(leftBraces, rightBraces))
    tests['{}'] = testBraces

    if leftBrackets == rightBrackets:
        testBrackets = (True,'')
    else:
        testBrackets = (False, 'Error: non closing brackets! "(": %d, ")": %d'%(leftBrackets, rightBrackets))
    tests['()'] = testBrackets
    return tests

def parseBins(string):
    matches = re.findall('bin\((.*?),(.*?)\)',string)
    return matches

def checkBins(string):
    matches = parseBins(string)
    search = '20<pt'
    match = [pt for pt, eta  in matches if search in pt]
    if match:
        test = (True, '')
    elif not match and len(matches) != 0:
        test = (False, 'Error: Bin starting at 20 GeV not found!\n\tMake sure the parenthesis and bin are appended!\n\tExample: bins(20<pt<30,0<abseta<2.5)')
    else:
        test = (False, 'Error: No bins found in the analysis file!\n\tMake sure the parenthesis and bin are appended!\n\tExample: bins(20<pt<30,0<abseta<2.5)')
    return test
        
def checkOccurences(string):
    test = True
    error = ''
    bins = re.findall('bin\(.*?\)',string)
    central_values = re.findall('central_value\(.*?\)',string)
    sys = re.findall('sys\((.*?),.*?\)',string)

    if len(central_values) != len(bins):
        message = 'Error: number of "central_value()" (%d) does not match number of "bin()" (%d)'%(len(central_values),len(bins))
        error += message + '\n'
        test = False

    unique_sys = set(sys)
    for el in unique_sys:
        if sys.count(el) != len(bins):
            message = 'WARNING: number of "sys(%s)" (%d) does not match number of "bin()" (%d)'%(el,sys.count(el),len(bins))
            error += message + '\n'

    return (test,error)
        

