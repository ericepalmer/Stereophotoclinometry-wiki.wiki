# Test F3F Procedures Block-5A - ITERATE LANDMARKS
```





export testID=F3F-Photo
export subTestID=F3F1
export dirID=test${subTestID}
export itID=01
export blockID=Block-5A-Iterate-Landmarks-${subTestID}-05cmIt${itID}

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $subTestID
echo $dirID
echo $itID
echo $blockID

date
pwd
ls -l



cp LMRKLIST.TXT make_script.in 

cat support/TAG100.in
bigmap -v
bigmap < support/TAG100.in
cp USED_MAPS.TXT LIST.TXT 
duplicates

cat make_script.in
ls -l /usr/local/bin/MAKE_LMRKLISTX
MAKE_LMRKLISTX 
cp scripts/make_scriptP.seed .
cat make_scriptP.seed
make_scriptP | tee run.sh
ls -l

ls run_script* > listRUN
while read line; do
echo $line
sed 's/\/usr\/local\/bin/\./g' $line > TEMP
mv TEMP $line
done < listRUN
head run_script01.b

cat INIT_LITHOS.TXT
./LITHOSP -v
nohup sh run.sh &

ls -l *.INN *.OOT
find_nofitP
sh support/logEvalP.sh

find_nofitP | tee log-fitP
sh support/iterateEval.sh
cat evalImg.txt 
cat evalLow.txt
cat evalOut.txt
cat evalRedo.txt


mkdir -p /SPC_Test/$testID/$dirID/log/log-${blockID}
mv *.INN *.OOT run* /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv log-fitP eval* /SPC_Test/$testID/$dirID/log/log-${blockID}/

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

bigmap < support/EVAL20.in
cp MAPFILES/EVAL20.MAP /SPC_Test/$testID/$dirID/log/log-${blockID}/EVAL20_${subTestID}_${itID}.MAP
if [ ! -f MAPFILES/TVAL20.MAP ]; then
  ln -s /SPC_Test/truth/TVAL20.MAP MAPFILES/TVAL20.MAP
fi
bigMapRef < support/MREF20.in
cp MAPFILES/MREF20.MAP /SPC_Test/$testID/$dirID/log/log-${blockID}/MREF20_${subTestID}_${itID}.MAP

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
