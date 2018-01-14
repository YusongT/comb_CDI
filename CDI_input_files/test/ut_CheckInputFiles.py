# Unit tests to develop the check of the text input from the Calibration groups, in order to process the CDI recommendations.
# author: Marko Stamenkovic (marko.stamenkovic@cern.ch)

# Import section
from routines.submission import loc, tagger, WP, algorithm, sample, flavour, testfile
import unittest
from routines.test import *
# Test definitions

class TestCheckInputs(unittest.TestCase):
    def test_checkAnalysis(self):
        print "\nRunning TestCheckInputs: test_checkAnalysis"
        wrong1 = 'Analys(ttbar_PDF,bottom,MV2c10,FixedCutBEff_60,AntiKt4EMTopoJets)' 
        wrong2 = 'Analysiss(ttbar_PDF,bottom,MV2c10,FixedCutBEff_60,AntiKt4EMTopoJets)' 
        right = 'Analysis(ttbar_PDF,bottom,MV2c10,FixedCutBEff_60,AntiKt4EMTopoJets)'
        test1 = checkAnalysis(wrong1)
        test2 = checkAnalysis(wrong2)
        test3 = checkAnalysis(right)
        self.assertFalse(test1[0])
        self.assertFalse(test2[0])
        self.assertTrue(test3[0])
        self.assertEqual(test1[1], '"Analysis()" not found in file, please check the spelling.')

    def test_checkAnalysisArguments(self):
        print "\nRunning TestCheckInputs: test_checkAnalysisArguments"
        correct = 'Analysis(ttbar_PDF,bottom,MV2c10,FixedCutBEff_60,AntiKt4EMTopoJets)'
        tests = checkAnalysisArguments(correct)
        self.assertEqual(tests['Analysis 1'][0][0], True)
        self.assertEqual(tests['Analysis 1'][1][0], True)
        self.assertEqual(tests['Analysis 1'][2][0], True)
        self.assertEqual(tests['Analysis 1'][3][0], True)
        self.assertEqual(tests['Analysis 1'][4][0], True)

        wrong = 'Analysis(ttbar_PDFia,bsssottom,M1V2c10,Fi2xedCutBEff_60,Ant1iKt4EMTopoJets)'
        tests = checkAnalysisArguments(wrong)
        self.assertEqual(tests['Analysis 1'][0][0], False)
        self.assertEqual(tests['Analysis 1'][1][0], False)
        self.assertEqual(tests['Analysis 1'][2][0], False)
        self.assertEqual(tests['Analysis 1'][3][0], False)
        self.assertEqual(tests['Analysis 1'][4][0], False)

    def test_checkBrackets(self):
        print "\nRunning TestCheckInputs: test_checkBrackets"
        correct = 'Analysis(){{}}'
        wrong = 'Analysis({{}'

        tests = checkBrackets(correct)
        self.assertTrue(tests['{}'][0])
        self.assertTrue(tests['()'][0])

        tests = checkBrackets(wrong)
        self.assertFalse(tests['{}'][0])
        self.assertFalse(tests['()'][0])

    def test_checkBins(self):
        print "\nRunning TestCheckInputs: test_checkBins"
        correct = 'bin(20<pt<30,0<abseta<2.5)\nbin(30<pt<40,0<abseta<2.5)'
        wrong1 = 'bin(25<pt<30,0<abseta<2.5)\nbin(30<pt<40,0<abseta<2.5)'
        wrong2 = 'bins(25<pt<30,0<abseta<2.5)\nbins(30<pt<40,0<abseta<2.5)'
        
        test = checkBins(correct)
        test1 = checkBins(wrong1)
        test2 = checkBins(wrong2)

        self.assertTrue(test[0])
        self.assertFalse(test1[0])
        self.assertFalse(test2[0])

    def test_checkOccurences(self):
        print "\nRunning TestCheckInputs: test_checkOccurences"
        with open(loc.TESTDATA + 'bjet_test.txt') as input:
            analysis = input.read()
        test = checkOccurences(analysis)
        self.assertEqual(test[1],'')

        with open(loc.TESTDATA + 'wrong_bjet_test.txt') as input:
            analysis = input.read()
        test = checkOccurences(analysis)
        self.assertFalse(test[0])

    def test_checkInput(self):
        print "\nRunning TestCheckInput: test_checkInput"
        with open(loc.TESTDATA + 'bjet_test.txt') as input:
            analysis = input.read()
        tests = checkInput(analysis)
        result = printTest(tests)
        self.assertTrue(result[0])

        with open(loc.TESTDATA + 'wrong_bjet_test.txt') as input:
            analysis = input.read()
        tests = checkInput(analysis)
        result = printTest(tests)
        self.assertFalse(result[0])

    def test_runTest(self):
        print "\nRunning TestCheckInput: test_runTest"
        runTest(loc.BJETS)
        runTest(loc.CJETS)
        runTest(loc.LJETS)
        




if __name__ == '__main__':
    unittest.main()
