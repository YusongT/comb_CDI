echo -e "make\n"
make

#export bjets=../CalibrationResults/analyses/2017-21-13TeV/bjets/ttbar_pdf/continuous/
#export cjets=../CalibrationResults/analyses/2017-21-13TeV/cjets/ttbarC/continuous/
#export ljets=../CalibrationResults/analyses/2017-21-13TeV/ljets/negative_tags/continuous/

export bjets=./bjets/
export cjets=./cjets/
export ljets=./ljets/



#export em_mv2c10_Binput = $bjets/*MV2c10*FixedCut*EM*.txt
#export em_dl1_Binput = $bjets/*DL1*FixedCut*EM*.txt
#export vr_mv2c10_Binput = $bjets/*MV2c10*FixedCut*VR*.txt
#export vr_dl1_Binput = $bjets/*DL1*FixedCut*VR*.txt
#
#export em_mv2c10_Cinput = $cjets/*MV2c10*FixedCut*EM*.txt
#export em_dl1_Cinput = $cjets/*DL1*FixedCut*EM*.txt
#export vr_mv2c10_Cinput = $cjets/*MV2c10*FixedCut*VR*.txt
#export vr_dl1_Cinput = $cjets/*DL1*FixedCut*VR*.txt
#
#export em_mv2c10_Linput = $ljets/*MV2c10*FixedCut*EM*.txt
#export em_dl1_Linput = $ljets/*DL1*FixedCut*EM*.txt
#export vr_mv2c10_Linput = $ljets/*MV2c10*FixedCut*VR*.txt
#export vr_dl1_Linput = $ljets/*DL1*FixedCut*VR*.txt

em_mv2c10_B=$bjets/btag_ttbarPDF_mc16ad_v1.2_21-2-29_MV2c10_FixedCutBEff_Continuous.txt
em_dl1_B=$bjets/btag_ttbarPDF_mc16ad_v1.2_21-2-29_DL1_FixedCutBEff_Continuous.txt
vr_mv2c10_B=$bjets/btag_ttbarPDF_mc16a-d_21-2-36_MV2c10_FixedCutBEff_Continuous_vrtrackjets.txt
vr_dl1_B=$bjets/btag_ttbarPDF_mc16a-d_21-2-36_DL1_FixedCutBEff_Continuous_vrtrackjets.txt

em_mv2c10_C=$cjets/ttbarC_MV2c10FixedCutBEff_Continuous_4bins_15_17_27Sep18.txt
em_dl1_C=$cjets/ttbarC_DL1FixedCutBEff_Continuous_4bins_15_17_27Sep18.txt
vr_mv2c10_C=$cjets/ttbarC_MV2c10FixedCutBEff_VRJetsContinuous_4bins_15_17_27Sep18.txt
vr_dl1_C=$cjets/ttbarC_DL1FixedCutBEff_VRJetsContinuous_4bins_15_17_27Sep18.txt

em_mv2c10_L=$ljets/NegTagZjets_AntiKt4EMTopoJets_MV2c10_Continuous_CDI_v4.txt
em_dl1_L=$ljets/NegTagZjets_AntiKt4EMTopoJets_DL1_Continuous_CDI_v4.txt
vr_mv2c10_L=$ljets/NegTagZjets_AntiKtVR30Rmax4Rmin02TrackJets_DL1_Continuous_CDI_v4.txt
vr_dl1_L=$ljets/NegTagZjets_AntiKtVR30Rmax4Rmin02TrackJets_DL1_Continuous_CDI_v4.txt

#####
if [ $(ls *.root | wc -l) -gt 0 ]; then
rm *.root; fi;
#rm out*.root


echo -e '\n'
echo 'Bottom'

#--MV2c10
if [ $(ls $em_mv2c10_B | wc -l) -gt 0 ]; then
./continuousPC $em_mv2c10_B; fi;
if [ $(ls $vr_mv2c10_B | wc -l) -gt 0 ]; then
./continuousPC $vr_mv2c10_B; fi;
if [ $(ls $em_mv2c10r_B | wc -l) -gt 0 ]; then
./continuousPC $em_mv2c10r_B; fi;
if [ $(ls $vr_mv2c10r_B | wc -l) -gt 0 ]; then
./continuousPC $vr_mv2c10r_B; fi;
mv out_bottom.root out_bottom_MV2c10.root
#--DL1
if [ $(ls $em_dl1_B | wc -l) -gt 0 ]; then
./continuousPC $em_dl1_B; fi;
if [ $(ls $vr_dl1_B | wc -l) -gt 0 ]; then
./continuousPC $vr_dl1_B; fi;
if [ $(ls $em_dl1r_B | wc -l) -gt 0 ]; then
./continuousPC $em_dl1r_B; fi;
if [ $(ls $vr_dl1r_B | wc -l) -gt 0 ]; then
./continuousPC $vr_dl1r_B; fi;
mv out_bottom.root out_bottom_DL1.root

echo -e '\n'
echo 'Light'

#--MV2c10
if [ $(ls $em_mv2c10_L | wc -l) -gt 0 ]; then
./continuousPC $em_mv2c10_L; fi;
if [ $(ls $vr_mv2c10_L | wc -l) -gt 0 ]; then
./continuousPC $vr_mv2c10_L; fi;
if [ $(ls $em_mv2c10r_L | wc -l) -gt 0 ]; then
./continuousPC $em_mv2c10r_L; fi;
if [ $(ls $vr_mv2c10r_L | wc -l) -gt 0 ]; then
./continuousPC $vr_mv2c10r_L; fi;
mv out_light.root out_light_MV2c10.root
#--DL1
if [ $(ls $em_dl1_L | wc -l) -gt 0 ]; then
./continuousPC $em_dl1_L; fi;
if [ $(ls $vr_dl1_L | wc -l) -gt 0 ]; then
./continuousPC $vr_dl1_L; fi;
if [ $(ls $em_dl1r_L | wc -l) -gt 0 ]; then
./continuousPC $em_dl1r_L; fi;
if [ $(ls $vr_dl1r_L | wc -l) -gt 0 ]; then
./continuousPC $vr_dl1r_L; fi;
mv out_light.root out_light_DL1.root

echo -e '\n'
echo 'Charm ttbar calibration'

#--MV2c10
if [ $(ls $em_mv2c10_C | wc -l) -gt 0 ]; then
./continuousPC $em_mv2c10_C; fi;
if [ $(ls $vr_mv2c10_C | wc -l) -gt 0 ]; then
./continuousPC $vr_mv2c10_C; fi;
if [ $(ls $em_mv2c10r_C | wc -l) -gt 0 ]; then
./continuousPC $em_mv2c10r_C; fi;
if [ $(ls $vr_mv2c10r_C | wc -l) -gt 0 ]; then
./continuousPC $vr_mv2c10r_C; fi;
mv out_charm.root out_charm_MV2c10.root
cp out_charm_MV2c10.root out_tau_MV2c10.root
#--DL1
if [ $(ls $em_dl1_C | wc -l) -gt 0 ]; then
./continuousPC $em_dl1_C; fi;
if [ $(ls $vr_dl1_C | wc -l) -gt 0 ]; then
./continuousPC $vr_dl1_C; fi;
if [ $(ls $em_dl1r_C | wc -l) -gt 0 ]; then
./continuousPC $em_dl1r_C; fi;
if [ $(ls $vr_dl1r_C | wc -l) -gt 0 ]; then
./continuousPC $vr_dl1r_C; fi;
mv out_charm.root out_charm_DL1.root
cp out_charm_DL1.root out_tau_DL1.root
 

root -l -b -q buildPseudoContinuousCDI.C+ 

if [ $(ls Continuous-CDI-*.root | wc -l) -gt 0 ]; then 
cp Continuous-CDI-*.root ../CalibrationResults/analyses/2017-21-13TeV/Continuous-CDI.root; fi;
