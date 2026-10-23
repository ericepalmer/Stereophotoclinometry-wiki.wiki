# Takes a list of image names and runs processCalMessenger on them
# John R. Weirich, 14 Aug 2020
# Moves needed files to the current directory (which should have the PDS_IF.IMG), processes image and SUMFILE, then places them in appropriate directories.
# 14 Apr 2021; updated to use location A
# 20 Apr 2021; updated to use location B

file=$1

list=`cat $file`

cd /Users/JW/columbia20/cubesRaditladiB/CDR_Images

\rm -f *.DAT *.SUM

for item in $list
do

	tmp=`echo $item | cut -c2-13`
	newSUM="C$tmp"

	\cp -f /Users/JW/columbia20/RaditladiHollows/SUMFILES/$item.SUM .

#exit
	echo "working on $item"
         /Users/JW/columbia20/cubesRaditladiB/bin/processCalMessenger C$item\_IF\_5.IMG| tee $item.INIT

	\rm -f $item.SUM

done

\mv -f *.SUM /Users/JW/columbia20/cubesRaditladiB/working/SUMFILES/
\mv -f *.DAT /Users/JW/columbia20/cubesRaditladiB/working/IMAGEFILES/


echo "finished!"
