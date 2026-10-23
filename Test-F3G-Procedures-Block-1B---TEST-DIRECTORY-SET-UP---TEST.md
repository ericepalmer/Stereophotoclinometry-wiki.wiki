# Block-1B - TEST DIRECTORY SET-UP - TEST
```







export testID=F3G-Nav
export subTestID=F3G2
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

cp lsupport/PICTLIST_orig.TXT lsupport/PICTLIST_test.TXT
rm test/PICTLIST.TXT
ln -s lsupport/PICTLIST_test.TXT test/PICTLIST.TXT

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
