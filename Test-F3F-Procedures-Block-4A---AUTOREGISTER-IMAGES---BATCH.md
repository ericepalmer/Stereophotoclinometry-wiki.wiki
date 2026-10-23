# Test F3F Procedures Block-4A - AUTOREGISTER IMAGES - BATCH
```





export testID=F3F-Photo
export dirID=orig
export blockID=Block-4A-Autoregister-Images-F3F-DSMapCamImages

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $dirID
echo $blockID

date
pwd
ls -l

cp lsupport/listImagesForAutoRegistering make_script.in
cat make_script.in
cp scripts/make_scriptA.seed .
cat make_scriptA.seed
make_scriptA
ls -l

ls -l /usr/local/bin/autoregister
nohup sh run_script.b &

ls -l *.INN *.OOT

sh support/iterateEval.sh
grep NOCORR evalOut.txt


ls -l TESTFILES | cut -d '.' -f 1 | rev | cut -d \  -f 1 | rev > listTEST
while read line; do
echo "Displaying TESTFILES/$line"
/opt/local/bin/display TESTFILES/$line
done < listTEST 
rm listTEST

rm ~/send/*
ls -l TESTFILES | cut -d '.' -f 1 | rev | cut -d \  -f 1 | rev > listTEST
while read line; do
echo $line
/opt/local/bin/convert TESTFILES/${line}.pgm ~/send/${line}.jpg
done < listTEST
rm listTEST


mkdir -p /SPC_Test/$testID/$dirID/log/log-${blockID}
mv make_script.in make_scriptA.seed /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv *.INN *.OOT run* eval* /SPC_Test/$testID/$dirID/log/log-${blockID}/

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
