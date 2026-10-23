# 28 Nov 2018
# John R. Weirich
# This script will combine cubes
# usage: 
# 13 Feb 2020: Updated to work with RG3
# 10 Jun 2020: Updated to work with IN1
# 17 Aug 2020: Update to work with Raditladi Basin
# 15 Apr 2021: Updated to work with Raditladi Basin location A
# 20 Apr 2021: Updated to work with Raditladi Basin location B

file=$1
list=`cat $file`

bigmap="RAB201"
directory="/Users/JW/columbia20/cubesRaditladiB"
ver="v1"

source /Users/JW/opt/miniconda3/etc/profile.d/conda.sh
conda activate isis

cd $directory


echo "IoverF-$bigmap.cub" > tinJRW
echo "$bigmap-a.cub" >> tinJRW
echo "$bigmap-i.cub" >> tinJRW
echo "$bigmap-e.cub" >> tinJRW

for i in $list
do
	cd $directory/$i/
	cubeit fromlist=../tinJRW to=$i\_$ver.cub
	

done

cd ..
rm tinJRW
