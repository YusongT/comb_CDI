pt_bins=300
bwB="0.9"
bwC="0.7"
bwL="0.8"
order=1
smooth_b_jets="true"
b_NP_set="5,3,2"
smooth_c_jets="true"
c_NP_set="4,4,3"
smooth_light_jets="true"
light_NP_set="12,5,4"
smooth_PFlow="true"
smooth_EMTopo="true"
smooth_Track="true"

#echo "Input file: $1"
#echo "Order: $2"
#echo "bwB $3"
#echo "Fourth arg (ptbins): $4"

# SmoothCDI $1 ".*_SF" $4 $bandwidth $2 $smooth_b_jets $b_NP_set $smooth_c_jets $c_NP_set $smooth_light_jets $light_NP_set
#SmoothCDI $1 "default_SF" $6 $3 $4 $5 $2 $smooth_b_jets $b_NP_set $smooth_c_jets $c_NP_set $smooth_light_jets $light_NP_set $smooth_PFlow $smooth_EMTopo $smooth_Track
SmoothCDI $1 ".*_SF" $6 $3 $4 $5 $2 $smooth_b_jets $b_NP_set $smooth_c_jets $c_NP_set $smooth_light_jets $light_NP_set $smooth_PFlow $smooth_EMTopo $smooth_Track
