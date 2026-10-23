# Block-2B - INGEST IMAGES - SUB-TEST-SPECIFIC
```






export testID=F3G-Nav
export subTestID=F3G2
export dirID=test
export blockID=Block-2B-IngestImages-SubTestSpecific-${subTestID}

cd /SPC_Test/$testID
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l




ls -l base/IMAGEFILES/


ls /SPC_Test/$testID/base/$subTestID/NOMINALS/P60* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > lsupport/listImagesG2andG3PolyCam
cat lsupport/listImagesG2andG3PolyCam

cat base/$subTestID/NOMINALS/README
while read line; do
ln -s ../../base/$subTestID/NOMINALS/${line}.NOM $dirID/NOMINALS/${line}.NOM
done < lsupport/listImagesG2andG3PolyCam
ls -l $dirID/NOMINALS


cat base/$subTestID/SUMFILES/README
while read line; do
ln -s ../../base/$subTestID/SUMFILES/${line}.SUM $dirID/SUMFILES/${line}.SUM
done < lsupport/listImagesG2andG3PolyCam
ls -l $dirID/SUMFILES


sed '$d' test/PICTLIST.TXT > TEMP1.TXT
ls base/IMAGEFILES/P60* | cut -d '/' -f 3 | cut -d '.' -f 1 > TEMP2.TXT
sed -i -e 's/^/ /' TEMP2.TXT
cat TEMP1.TXT > test/PICTLIST.TXT
cat TEMP2.TXT >> test/PICTLIST.TXT
echo END >> test/PICTLIST.TXT
rm TEMP1.TXT TEMP2.TXT
cat test/PICTLIST.TXT


awk '/P60/ { print $1 }' lsupport/listG2PolyCamImagesIn100mRegionCenteredOnTAG1 > lsupport/listImagesForRegistering
awk '/P60/ { print $1 }' lsupport/listG3PolyCamImagesIn100mRegionCenteredOnTAG1 >> lsupport/listImagesForRegistering
sed -i -e 's/^/ /' lsupport/listImagesForRegistering
echo END >> lsupport/listImagesForRegistering

cat lsupport/listImagesForRegistering

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
