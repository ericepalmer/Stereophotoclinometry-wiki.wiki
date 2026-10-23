# Block-2A - INGEST IMAGES - TEST-SPECIFIC
```






export testID=F3G-Nav
export blockID=Block-2A-IngestImages-TestSpecific

cd /SPC_Test/$testID
script

echo $testID
echo $blockID

date
pwd
ls -l



ls /SPC_Test/F3-source/G2-DS-MapCam/IMAGEFILES/M60* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > lsupport/listImagesG2MapCam
while read line; do
ln -s /SPC_Test/F3-source/G2-DS-MapCam/IMAGEFILES/${line}.DAT base/IMAGEFILES/${line}.DAT
done < lsupport/listImagesG2MapCam

ls /SPC_Test/F3-source/G2-and-G3-DS-PolyCam/IMAGEFILES/P60* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > lsupport/listImagesG2andG3PolyCam
while read line; do
ln -s /SPC_Test/F3-source/G2-and-G3-DS-PolyCam/IMAGEFILES/${line}.DAT base/IMAGEFILES/${line}.DAT
done < lsupport/listImagesG2andG3PolyCam

ls -l base/IMAGEFILES/

echo "This directory also contains the .DAT files for Detailed Survey MapCam and PolyCam images." >> base/IMAGEFILES/README
echo "Detailed Survey MapCam images filenames begin M60" >> base/IMAGEFILES/README
echo "Detailed Survey PolyCam images filenames begin P60" >> base/IMAGEFILES/README
echo "Baseball Diamond Nadir PolyCam image filenames end G2" >> base/IMAGEFILES/README
echo "Baseball Diamond Off-Nadir (Stereo) image filenames end G3" >> base/IMAGEFILES/README
cat base/IMAGEFILES/README

rsync -ha /SPC_Test/F3-source/G2-DS-MapCam/perturbed-NOMINALS/ orig/NOMINALS/
ls -l orig/NOMINALS

rsync -ha /SPC_Test/F3-source/G2-DS-MapCam/perturbed-SUMFILES/ orig/SUMFILES/
ls -l orig/SUMFILES


ls base/IMAGEFILES/M* | cut -d '/' -f 3 | cut -d '.' -f 1 > orig/PICTLIST.TXT
ls base/IMAGEFILES/P* | cut -d '/' -f 3 | cut -d '.' -f 1 >> orig/PICTLIST.TXT

ls base/IMAGEFILES/M* | cut -d '/' -f 3 | cut -d '.' -f 1 > orig/PICTLIST.TXT
ls base/IMAGEFILES/P59* | cut -d '/' -f 3 | cut -d '.' -f 1 >> orig/PICTLIST.TXT

sed -i -e 's/^/ /' orig/PICTLIST.TXT 
echo END >> orig/PICTLIST.TXT
cat orig/PICTLIST.TXT

awk '/M60/ { print $1 }' lsupport/listG2MapCamImagesIn100mRegionCenteredOnTAG1 > lsupport/listImagesForRegistering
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
