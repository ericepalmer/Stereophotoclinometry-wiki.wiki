# Test F3F Procedures Block-1B - TEST DIRECTORY SET-UP - TEST
```







export testID=F3F-Photo
export subTestID=F3F1
export dirID=test${subTestID}
export blockID=Block-1B-TestDirSetUp-Test-${subTestID}

cd /SPC_Test/$testID
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l

mkdir $dirID
rsync --delete  -ha orig/ $dirID/
ls -l $dirID


cp lsupport/PICTLIST_orig.TXT lsupport/PICTLIST_test${subTestID}.TXT
rm $dirID/PICTLIST.TXT
ln -s lsupport/PICTLIST_test${subTestID}.TXT $dirID/PICTLIST.TXT
ls -l $dirID/PICTLIST.TXT
cat $dirID/PICTLIST.TXT

rm $dirID/INIT_LITHOS.TXT

ln -s lsupport/INIT_LITHOS_mcewen.TXT $dirID/INIT_LITHOS.TXT

ln -s lsupport/INIT_LITHOS_lunar.TXT $dirID/INIT_LITHOS.TXT

ln -s lsupport/INIT_LITHOS_orex1.TXT $dirID/INIT_LITHOS.TXT

ls -l $dirID/INIT_LITHOS.TXT
cat $dirID/INIT_LITHOS.TXT

ln -s ../base/localbin/F3F-lithos $dirID/LITHOS 
ln -s ../base/localbin/lithosP-F3F $dirID/LITHOSP


Block Complete
date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
