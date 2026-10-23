# Block-1B - TEST DIRECTORY SET-UP - TEST
## Edited from Block-1B - TEST DIRECTORY SET-UP - TEST made by Diane Lambert to suit the F3E-Limb test
```








export testID=F3E-Limbs
export subTestID=F3E2
export blockID=Block-1B-TestDirSetUp-Test-${subTestID}

cd /SPC_Test/$testID
script

echo $testID
echo $subTestID
echo $blockID

date
pwd
ls -l

rsync --delete  -ha orig/ test/
ls -l test

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
