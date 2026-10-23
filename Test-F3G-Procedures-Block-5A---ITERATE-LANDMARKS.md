# Block-5A - ITERATE LANDMARKS
```





export testID=F3G-Nav
export subTestID=NONE
export dirID=orig
export blockID=Block-5A-Iterate-Landmarks-PostRegistrationOfDSNavCamImages

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l



cp LMRKLIST.TXT make_script.in 

cat support/TAG100.in
ls -l /usr/local/bin/bigmap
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

cat INIT_LITHOS.TXT
lithosP -v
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

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
