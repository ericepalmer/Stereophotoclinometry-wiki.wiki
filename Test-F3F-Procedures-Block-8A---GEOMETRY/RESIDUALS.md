# Test F3F Procedures Block 8A - GEOMETRY/RESIDUALS
```







export testID=F3F-Photo
export subTestID=F3F1
export dirID=test${subTestID}
export blockID=Block-8A-ResidualsGeometry-${subTestID}-post5cmTile

cd /SPC_Test/$testID/$dirID
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l


cp USED_MAPS.TXT LIST.TXT
duplicates
mv make_script.in listLMRKS
nohup sh support/batchCheck.sh listLMRKS &
cat tmpResults.txt


echo 5 .005 .0002 | residuals

grep ">>" RESIDUALS.TXT

cat MAPINFO.TXT
sort -k7 MAPINFO.TXT | head


cat PICINFO.TXT
awk '/\*/ { print $1,$8,$9 }' PICINFO.TXT | grep -v " 0 " | sort -k 3n



if [ ! -d /SPC_Test/$testID/back/back_${blockID} ]; then
  mkdir -p /SPC_Test/$testID/back/back_${blockID}
fi
rsync --exclude=*.DAT --exclude=*.pgm -ha /SPC_Test/$testID/$dirID/ /SPC_Test/$testID/back/back_${blockID}/

echo "120" > geometry.in
echo "15" >> geometry.in
echo "y" >> geometry.in
echo "n" >> geometry.in
geometry < geometry.in

echo 5 .005 .0002 | residuals
grep ">>" RESIDUALS.TXT
sort -k7 MAPINFO.TXT | head
awk '/\*/ { print $1,$8,$9 }' PICINFO.TXT | grep -v " 0 " | sort -k3

mkdir -p log/log-${blockID}
cp tmpResults.txt log/log-${blockID}
mkdir -p log/log-residuals-${blockID}
cp RESIDUALS.TXT MAPINFO.TXT PICINFO.TXT RANGES_SOLVED.TXT LMKVECS.TXT log/log-residuals-${blockID}/

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
