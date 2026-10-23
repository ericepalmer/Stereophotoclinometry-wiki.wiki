# Test F3G Procedures Block-9 - CAPTURE SCOBJ
```






export testID=F3G-Nav
export subTestID=F3G2
export dirID=test
export stateID=3_post5cmTile
export blockID=Block-9-CaptureSCOBJ-${subTestID}-${stateID}

cd /SPC_Test/$testID/$dirID
script

echo $testID
echo $subTestID
echo $dirID
echo $stateID
echo $blockID

date
pwd
ls -l

ls -l SUMFILES/P60* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > listSUM

echo "`date`: `pwd` SCOBJ_${subTestID}_${stateID}" > scobj_${subTestID}_${stateID}
bash
while read line; do
  echo -n $line >> scobj_${subTestID}_${stateID}
  grep SCOBJ SUMFILES/${line}.SUM >> scobj_${subTestID}_${stateID}
done < listSUM
exit
cat scobj_${subTestID}_${stateID}

echo "`date`: `pwd` CZ_${subTestID}_${stateID}" > cz_${subTestID}_${stateID}
bash
while read line; do
  echo -n $line >> cz_${subTestID}_${stateID}
  grep CZ SUMFILES/${line}.SUM >> cz_${subTestID}_${stateID}
done < listSUM
exit
cat cz_${subTestID}_${stateID}


if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi
mv scobj_${subTestID}_${stateID} /SPC_Test/$testID/log/
mv cz_${subTestID}_${stateID} /SPC_Test/$testID/log/

date
exit


mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
