# Script containing tests to be passed for the submission of Calibration text files from Calibration groups
# author: Marko Stamenkovic (marko.stamenkovic@cern.ch)

# Import section
from routines.submission import tagger, WP, algorithm, sample, flavour, loc, testfile
import re
import glob, os
def checkAnalysis(string):
    '''
    Test if Analysis is inside the text input
    '''
    if 'Analysis(' in string:
        test = True
        error = ''
    else:
        test = False
        error = '"Analysis()" not found in file, please check the spelling.\n'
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
        err = 'Error: Impossible to parse the Analysis(,,,,) line:\n\tCorrect syntax: Analysis(sample, flavour, tagger, WP, algorithm)\n\t Example: Analysis(ttbar_PDF, bottom, MV2c10, FixedCutBEff_60, AntiKt4EMTopoJets)\n'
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
    leftBrackets = string.count('{')
    rightBrackets = string.count('}')
    leftBraces = string.count('(')
    rightBraces = string.count(')')
    tests = {}
    if leftBraces == rightBraces:
        testBraces = (True,'')
    else:
        testBraces = (False, 'Error: non closing braces! "(": %d, ")": %d'%(leftBraces, rightBraces))
    tests['()'] = testBraces

    if leftBrackets == rightBrackets:
        testBrackets = (True,'')
    else:
        testBrackets = (False, 'Error: non closing brackets! "{": %d, "}": %d\n'%(leftBrackets, rightBrackets))
    tests['{}'] = testBrackets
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
            message = '\tWARNING: number of "sys(%s)" (%d) does not match number of "bin()" (%d)'%(el,sys.count(el),len(bins))
            error += message + '\n'

    return (test,error)

arguments = { 0 : 'Sample', 
              1 : 'Flavour',    
              2 : 'Tagger',    
              3 : 'Working Point',    
              4 : 'Algorithm',    
        }

lsTest = ['Test Analysis', 'Test Analysis Arguments', 'Test Braces', 'Test Brackets', 'Test Bins', 'Test Occurences']
def printTest(tests):
    passed = True
    message = ''
    for el in lsTest:
        if type(tests[el]) == tuple:
            message += '%s : %s \n\t%s \n'%(el, tests[el][0], tests[el][1])
            if tests[el][0] == False:
                passed = False
        elif type(tests[el]) == dict:
            message += '%s: \n'%el
            for t in tests[el]:
                for i in range(len(tests[el][t])):
                    message += '\tTest %s : %s \n \t%s\n'%(arguments[i], tests[el][t][i][0], tests[el][t][i][1])
                    if tests[el][t][i][0] == False:
                        passed = False
    return (passed, message)

def checkInput(string):
    tests = {}
    tests['Test Analysis'] = checkAnalysis(string)
    tests['Test Analysis Arguments'] = checkAnalysisArguments(string)
    brackets = checkBrackets(string)
    tests['Test Brackets'] = brackets['{}']
    tests['Test Braces'] = brackets['()']
    tests['Test Bins'] = checkBins(string)
    tests['Test Occurences'] = checkOccurences(string)
    return tests

def runTest(location):
    passed = True
    print "Running tests for submitted text files."
    print "Location: %s"%location
    fullresult = []
    files = glob.glob(location + '*.txt')
    for f in files:
        with open(f) as input:
            print "\033[94mFile: %s\033[0m"%os.path.basename(f)
            text = input.read()
            result = printTest(checkInput(text))
            if not result[0]:
                fullresult.append((f,'\033[91m Failed \033[0m'))
                passed = False
                print result[1]
            else: 
                print '\033[92m OK \033[0m'
                fullresult.append((f,'\033[92m OK \033[0m'))
    print "\n\033[95mSummary of the result: \033[0m"
    for element in fullresult:
        stream = '%-*s : \t%s'%(60,os.path.basename(element[0]),element[1])
        print stream
    return passed
