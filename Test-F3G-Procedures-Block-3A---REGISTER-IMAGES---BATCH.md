# Block-3A - REGISTER IMAGES - BATCH
```





export testID=F3G-Nav
export subTestID=NONE
export dirID=orig
export blockID=Block-3A-Register-Images-F3G-GenericImages

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l

cp ../base/registeredSUMFILES_G2MapCam/M60* SUMFILES/
ls -l SUMFILES/M60*

cp ../base/registered-${subTestID}-SUMFILES/P60* ../base/$subTestID/SUMFILES/
ls -l SUMFILES/P60*
ls -l ../base/$subTestID/SUMFILES/

cp lsupport/listImagesForRegistering make_script.in
cat make_script.in
cp scripts/make_scriptR.SEED make_scriptR.seed
cat make_scriptR.seed
make_scriptR
ls -l

register -v
nohup sh run_script.b &

ls -l *.INN *.OOT

ls -l *.OOT | grep -v 5920
sh support/registerEval.sh
cat evalOut.txt
cat evalBad.txt 
cat evalGood.txt


ls TESTFILES > listTemp
while read line; do
echo "Displaying TESTFILES/$line"
display TESTFILES/$line
done < listTemp 
rm listTemp

convert TESTFILES/*.pgm ~/send/*.jpg


mkdir -p /SPC_Test/$testID/$dirID/log/log-${blockID}
mv make_script.in make_scriptR.seed /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv *.INN *.OOT run* /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv eval* /SPC_Test/$testID/$dirID/log/log-${blockID}/

sh rem_script.b
rm TESTFILES/*
rm nohup.out

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
