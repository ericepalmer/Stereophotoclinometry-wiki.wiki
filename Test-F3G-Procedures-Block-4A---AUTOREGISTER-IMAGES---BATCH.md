# Block-4A - AUTOREGISTER IMAGES - BATCH
```





export testID=F3G-Nav
export subTestID=NONE
export dirID=orig
export blockID=Block-4A-Autoregister-Images-F3G-GenericMapCamImages

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l

cp lsupport/listImagesForRegistering make_script.in
cat make_script.in
cp scripts/make_scriptA.seed .
cat make_scriptA.seed
make_scriptA
ls -l

ls -l /usr/local/bin/autoregister
nohup sh run_script.b &

ls -l *.INN *.OOT

sh support/logEvalP.sh


ls TESTFILES > listTemp
while read line; do
echo "Displaying $line"
display TESTFILES/$line
done < listTemp 
rm listTemp

convert TESTFILES/*.pgm TESTFILES/*.jpg
cp TESTFILES/*.jpg ~/send


mkdir -p /SPC_Test/$testID/$dirID/log/log-${blockID}
mv make_script.in make_scriptA.seed /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv *.INN *.OOT run* /SPC_Test/$testID/$dirID/log/log-${blockID}/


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
