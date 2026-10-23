# Test F3F Procedures Block-2A - INGEST IMAGES - TEST-SPECIFIC
```






export testID=F3F-Photo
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

ls /SPC_Test/F3-source/H2-DS-PolyCam-Nadir/IMAGEFILES/P60* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > lsupport/listImagesH2PolyCam
while read line; do
ln -s /SPC_Test/F3-source/H2-DS-PolyCam-Nadir/IMAGEFILES/${line}.DAT base/IMAGEFILES/${line}.DAT
done < lsupport/listImagesH2PolyCam

ls /SPC_Test/F3-source/H3-DS-PolyCam-Stereo-v5/IMAGEFILES/P60* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > lsupport/listImagesH3PolyCam
while read line; do
ln -s /SPC_Test/F3-source/H3-DS-PolyCam-Stereo-v5/IMAGEFILES/${line}.DAT base/IMAGEFILES/${line}.DAT
done < lsupport/listImagesH3PolyCam

ls -l base/IMAGEFILES/

echo "This directory also contains the .DAT files for Detailed Survey MapCam and PolyCam images." >> base/IMAGEFILES/README
echo "Detailed Survey MapCam images filenames begin M60" >> base/IMAGEFILES/README
echo "Detailed Survey PolyCam images filenames begin P60" >> base/IMAGEFILES/README
echo "Baseball Diamond Nadir PolyCam image filenames end H2" >> base/IMAGEFILES/README
echo "Baseball Diamond Off-Nadir (Stereo) image filenames end H3" >> base/IMAGEFILES/README
cat base/IMAGEFILES/README

rsync -ha /SPC_Test/F3-source/G2-DS-MapCam/perturbed-NOMINALS/ orig/NOMINALS/
rsync -ha /SPC_Test/F3-source/H2-DS-PolyCam-Nadir/perturbed-NOMINALS/ orig/NOMINALS/
rsync -ha /SPC_Test/F3-source/H3-DS-PolyCam-Stereo-v5/perturbed-NOMINALS/ orig/NOMINALS/
ls -l orig/NOMINALS

rsync -ha /SPC_Test/F3-source/G2-DS-MapCam/perturbed-SUMFILES/ orig/SUMFILES/
rsync -ha /SPC_Test/F3-source/H2-DS-PolyCam-Nadir/perturbed-SUMFILES/ orig/SUMFILES/
rsync -ha /SPC_Test/F3-source/H3-DS-PolyCam-Stereo-v5/perturbed-SUMFILES/ orig/SUMFILES/
ls -l orig/SUMFILES


ls base/IMAGEFILES/M* | cut -d '/' -f 3 | cut -d '.' -f 1 > orig/PICTLIST.TXT
ls base/IMAGEFILES/P* | cut -d '/' -f 3 | cut -d '.' -f 1 >> orig/PICTLIST.TXT
sed -i -e 's/^/ /' orig/PICTLIST.TXT 
echo END >> orig/PICTLIST.TXT
cat orig/PICTLIST.TXT

awk '/M60/ { print $1 }' lsupport/listG2MapCamImagesIn100mRegionCenteredOnTAG1 > lsupport/listImagesForRegistering
awk '/P60/ { print $1 }' lsupport/listH2PolyCamImagesIn100mRegionCenteredOnTAG1 >> lsupport/listImagesForRegistering
awk '/P60/ { print $1 }' lsupport/listH3PolyCamImagesIn100mRegionCenteredOnTAG1 >> lsupport/listImagesForRegistering
sed -i -e 's/^/ /' lsupport/listImagesForRegistering
echo END >> lsupport/listImagesForRegistering
awk '/M60/ { print $1 }' lsupport/listG2MapCamImagesIn100mRegionCenteredOnTAG1 > lsupport/listImagesForAutoRegistering
sed -i -e 's/^/ /' lsupport/listImagesForAutoRegistering
echo END >> lsupport/listImagesForAutoRegistering
cat lsupport/listImagesForRegistering
cat lsupport/listImagesForAutoRegistering

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
