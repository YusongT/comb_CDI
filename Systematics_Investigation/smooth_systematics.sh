#!/bin/bash

here='/home/haydensmith/data3/qualification_task/cdi-studies/comb_CDI_1/comb_CDI/Systematics_Investigation'
main='/home/haydensmith/data3/qualification_task/cdi-studies/comb_CDI_1/comb_CDI/'




#cd $main
#source build.sh


#cd $here


for file in inputs/*.txt; do
    echo $file
    cp $file $main/CalibrationResults/analyses/2017-21-13TeV/bjets/ttbar_pdf
    cd $main/CalibrationResults/analyses/2017-21-13TeV/bjets/ttbar_pdf
    mv $file btag_ttbarPDF_mc16ad_v2.0_21-2-53_MV2c10_FixedCutBEff_70.txt
    cd $main/CalibrationResults
    source run.sh
    mv 2017-21-13TeV-MC16-CDI_smooth.root smooth_CDI_$file.root
    cd $here
done