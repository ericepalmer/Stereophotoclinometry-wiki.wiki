#!/bin/bash
# 08 Jul 2020
#	John R. Weirich
# Uses Eric's t.phasei program to extract phase, emission, and incidence
# (a,e,i)from the SPC directory.
# 14 Apr 2021; Updated to work with newest version of t.phasei and location A
# t.phasei version 1.1 updated 25 Nov 2020
# 20 Apr 2021; Updated to work with location B
# 07 May 2021; Updated directory references, now runs Nathair Facula 130 km
#              across

# Usage: Run from columbia20/RaditladiHollows
# Usage: sh <path>/aeiFromSPC.sh <file img list> <bigmap>

file=$1
bigmap=$2

if [ -z $file ]; then
        echo "Please select a file name of images to run"
	echo "Usage: <program> <Image File> <Bigmap>"
        exit
fi

if [ -z $bigmap ]; then
        echo "Please select a bigmap to run"
        echo "Usage: <program> <Image File> <Bigmap>"
        exit
fi

cubDir="/Users/JW/SSW19/cubesNathairFacula120m"
DTMsize=1085

source /Users/JW/opt/miniconda3/etc/profile.d/conda.sh
conda activate isis

list=`grep -v "#" $file | cut -c 1-12`
bigCnt=0
total=`wc -l $file`

program="t.phasei"

for i in $list
do
	
	ti=`echo $i | cut -c 2-12`
	ci="C$ti"
	
	echo "Starting $i"

	cd SUMFILES
	relink.sh $ci.SUM XXXXXXXXXXXX.SUM
	cd ..

	cd IMAGEFILES
	relink.sh $ci.DAT XXXXXXXXXXXX.DAT
	cd ..

	echo $bigmap > tmpJRW
	echo XXXXXXXXXXXX >> tmpJRW
	/Users/JW/bin/$program < tmpJRW

	mkdir -p $cubDir/$i
	ascii2isis from=$bigmap-a.TXT to=$cubDir/$i/$bigmap-a.cub samples=$DTMsize lines=$DTMsize	
	ascii2isis from=$bigmap-e.TXT to=$cubDir/$i/$bigmap-e.cub samples=$DTMsize lines=$DTMsize
	ascii2isis from=$bigmap-i.TXT to=$cubDir/$i/$bigmap-i.cub samples=$DTMsize lines=$DTMsize

	mv $bigmap-a.TXT $bigmap-e.TXT $bigmap-i.TXT $cubDir/$i/
	echo "done with $i"
done


exit
