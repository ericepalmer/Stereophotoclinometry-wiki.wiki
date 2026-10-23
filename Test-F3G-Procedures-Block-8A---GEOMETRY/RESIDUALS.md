# Test F3G Procedures Block 8A - GEOMETRY/RESIDUALS
```







export testID=F3G-Nav
export subTestID=NONE
export dirID=orig
export blockID=Block-8A-ResidualsGeometry-${subTestID}-post10cmTile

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
sort -k7 MAPINFO.TXT


cat PICINFO.TXT
awk '/\*/ { print $1,$8,$9 }' PICINFO.TXT | grep -v " 0 "


if [ ! -d /SPC_Test/$testID/back/back_${blockID} ]; then
  mkdir -p /SPC_Test/$testID/back/back_${blockID}
  mkdir -p /SPC_Test/$testID/back/back_${blockID}_DS_POLYCAM_NOMINALS
  mkdir -p /SPC_Test/$testID/back/back_${blockID}_DS_POLYCAM_SUMFILES 
fi
rsync --exclude=*.DAT --exclude=*.pgm -ha /SPC_Test/$testID/$dirID/ /SPC_Test/$testID/back/back_${blockID}/
rsync -ha /SPC_Test/$testID/base/$subTestID/NOMINALS/ /SPC_Test/$testID/back/back_${blockID}_DS_POLYCAM_NOMINALS/
rsync -ha /SPC_Test/$testID/base/$subTestID/SUMFILES/ /SPC_Test/$testID/back/back_${blockID}_DS_POLYCAM_SUMFILES/

echo "120" > geometry.in
echo "15" >> geometry.in
echo "y" >> geometry.in
echo "n" >> geometry.in
geometry < geometry.in

echo 5 .005 .0002 | residuals
grep ">>" RESIDUALS.TXT
sort -k7 MAPINFO.TXT
cat PICINFO.TXT
awk '/\*/ { print $1,$8,$9 }' PICINFO.TXT | grep -v " 0 "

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
