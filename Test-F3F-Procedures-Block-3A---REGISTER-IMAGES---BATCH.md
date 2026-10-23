# Test F3F Procedures Block-3A - REGISTER IMAGES - BATCH
```





export testID=F3F-Photo
export dirID=orig
export blockID=Block-3A-Register-Images-F3F-DSImages

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $dirID
echo $blockID

date
pwd
ls -l

cp ../base/registeredSUMFILES_G2MapCam/M60* SUMFILES/
ls -l SUMFILES/M60*
cp ../base/registeredSUMFILES_H2PolyCam/P60* SUMFILES/
cp ../base/registeredSUMFILES_H3PolyCam/P60* SUMFILES/
ls -l SUMFILES/P60*

cp lsupport/listImagesForRegistering make_script.in
cat make_script.in
cp scripts/make_scriptR.SEED make_scriptR.seed
cat make_scriptR.seed
make_scriptR
ls -l

register -v
nohup sh run_script.b &

ls -l *.INN *.OOT

ls -l *.OOT | grep -v 7478
sh support/registerEval.sh
cat evalOut.txt
cat evalBad.txt 
cat evalGood.txt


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
mv make_script.in make_scriptR.seed /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv *.INN *.OOT run* /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv eval* /SPC_Test/$testID/$dirID/log/log-${blockID}/

sh rem_script.b
rm TESTFILES/*
rm nohup.out

rsync -ha SUMFILES/M60* ../base/registeredSUMFILES_G2MapCam/
rsync -ha SUMFILES/P60*H2.SUM ../base/registeredSUMFILES_H2PolyCam/
rsync -ha SUMFILES/P60*H3.SUM ../base/registeredSUMFILES_H3PolyCam/

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
