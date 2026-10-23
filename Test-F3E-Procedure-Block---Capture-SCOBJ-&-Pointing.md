# Test F3E Procedure Block - Capture Scobj & Pointing
## Edited from Block-9 - CAPTURE SCOBJ - TEST made by Diane Lambert to suit the F3E-Limb test
```






export testID=F3E-Limbs
export subTestID=F3E2
export dirID=test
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


ls -l SUMFILES/P1F3E05H0001* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0002* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0003* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0004* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt

ls -l SUMFILES/P1F3E05H0001* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0002* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0003* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0004* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E1* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt

ls -l SUMFILES/P1F3E05H0001* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0002* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0003* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0004* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E2* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt

ls -l SUMFILES/P1F3E05H0001* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0002* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0003* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0004* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E3* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt

ls -l SUMFILES/P1F3E05H0001* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0002* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0003* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0004* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E4* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt

ls -l SUMFILES/P1F3E05H0005* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0006* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0007* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0008* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
 
ls -l SUMFILES/P1F3E05H0005* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0006* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0007* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0008* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E1* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
 
ls -l SUMFILES/P1F3E05H0005* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0006* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0007* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0008* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E2* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
 
ls -l SUMFILES/P1F3E05H0005* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0006* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0007* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0008* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E3* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
 
ls -l SUMFILES/P1F3E05H0005* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0006* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0007* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E05H0008* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
ls -l SUMFILES/P1F3E4* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> imgname.txt
 


echo "`date`: `pwd` SCOBJ_${subTestID}_${stateID}" > scobj_${subTestID}_${stateID}
bash
while read line; do
  echo -n $line >> scobj_${subTestID}_${stateID}
  grep SCOBJ SUMFILES/${line}.SUM >> scobj_${subTestID}_${stateID}
done < imgname.txt
exit
cat scobj_${subTestID}_${stateID}

echo "`date`: `pwd` CZ_${subTestID}_${stateID}" > cz_${subTestID}_${stateID}
bash
while read line; do
  echo -n $line >> cz_${subTestID}_${stateID}
  grep CZ SUMFILES/${line}.SUM >> cz_${subTestID}_${stateID}
done < imgname.txt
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
