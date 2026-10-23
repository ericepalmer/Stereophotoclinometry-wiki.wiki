# Aug 5 2018 - John R. Weirich
# Run e.rawMOSAICXjrw for all bigmaps in MosaicList
# Requires lots of directory setup
# Run from $dir/working/
# Modified Nov 21 to work with RG2 and loop over images instead of over bigmaps
# Modified 14 Aug 2020 to work with Mercury
# Usage : sh rawMOSAICIoverF.sh <bigmap> <list of unmodified SUMFILES>
# 14 Apr 2021; updated for location A
# 20 Apr 2021; updated for location B

bigmap=$1
Img=$2
list=`cat $Img`

KDIR="/Users/JW/columbia20/cubesRaditladiB/"

echo "$bigmap"

source /Users/JW/opt/miniconda3/etc/profile.d/conda.sh
conda activate isis


for i in $list
do

 RtStr=`echo "$i" | cut -c2-13`
 SUMFILE="C$RtStr"
# echo $SUMFILE
# lastFive=`echo $SUMFILE | cut -c6-`
# echo $lastFive


  echo $SUMFILE > MOSAIC.TXT
  echo "END" >> MOSAIC.TXT

  echo $bigmap > tinJRW
  grep $SUMFILE $KDIR/CDR_Images/process_calibrated.log | tail -1 | cut -c18-29 >> tinJRW
  echo "0" >> tinJRW
  $KDIR/bin/rawMosaic < tinJRW

  mv -f raw.txt IoverF-$bigmap.txt
  ascii2isis from=IoverF-$bigmap.txt to=IoverF-$bigmap.cub samples=851 lines=851
  mkdir -p ../$i
  mv -f IoverF* ../$i/

# exit
done 
