echo -e "make\n"
make

export bjets=../CalibrationResults/analyses/2017-21-13TeV/bjets/ttbar_pdf/continuous/
export cjets=../CalibrationResults/analyses/2017-21-13TeV/cjets/ttbarC/continuous/
export ljets=../CalibrationResults/analyses/2017-21-13TeV/ljets/negative_tags/continuous/

#####
if [ $(ls *.root | wc -l) -gt 0 ]; then
rm *.root; fi;
#rm out*.root

echo -e '\n'
echo 'Bottom'

#---bjets
for binput in $bjets/*d_*FixedCut*.txt
do
if [ $(ls $binput | wc -l) -gt 0 ]; then
./continuousPC $binput; fi;
done 

echo -e '\n'
echo 'Light'

#---ljets
for linput in $ljets/*.txt
do
if [ $(ls $linput | wc -l) -gt 0 ]; then
./continuousPC $linput; fi;
done 

echo -e '\n'
echo 'Charm ttbar calibration'

#---cjets
for cinput in $cjets/*FixedCut*.txt
do
if [ $(ls $cinput | wc -l) -gt 0 ]; then
./continuousPC $cinput; fi;
done 
cp out_charm.root out_tau.root
 

root -l -b -q buildPseudoContinuousCDI.C+ 

if [ $(ls Continuous-CDI-*.root | wc -l) -gt 0 ]; then 
cp Continuous-CDI-*.root ../CalibrationResults/analyses/2017-21-13TeV/Continuous-CDI.root; fi;
