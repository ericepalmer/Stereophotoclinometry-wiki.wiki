# Block-1A - TEST DIRECTORY SET-UP - ORIG
## Edited from Block-1A - TEST DIRECTORY SET-UP - ORIG made by Diane Lambert to suit the F3E-Limb test
```






export testID=F3E-Limbs
export blockID=Block-1A-TestDirSetUp-Orig

cd /SPC_Test/$testID
script

echo $testID
echo $blockID

date
pwd
ls -l

rsync --delete -ha ../F3-base/orig .

echo END > lsupport/PICTLIST_orig.TXT
rm -r orig/lsupport
ln -s ../lsupport/ orig/lsupport
rm orig/PICTLIST.TXT
ln -s lsupport/PICTLIST_orig.TXT orig/PICTLIST.TXT

ls -l orig
cat orig/README


ls /SPC_Test/F3-base/base/IMAGEFILES/M59* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev > lsupport/listImagesF3base
ls /SPC_Test/F3-base/base/IMAGEFILES/P59* | cut -d '.' -f 1 | rev | cut -d '/' -f 1 | rev >> lsupport/listImagesF3base

while read line; do
ln -s /SPC_Test/F3-base/base/IMAGEFILES/${line}.DAT base/IMAGEFILES/${line}.DAT
done < lsupport/listImagesF3base

cp /SPC_Test/F3-base/base/IMAGEFILES/README base/IMAGEFILES/

ls -l base/IMAGEFILES
cat base/IMAGEFILES/README

ls base/IMAGEFILES/M* | cut -d '/' -f 3 | cut -d '.' -f 1 > orig/PICTLIST.TXT
ls base/IMAGEFILES/P* | cut -d '/' -f 3 | cut -d '.' -f 1 >> orig/PICTLIST.TXT
sed -i -e 's/^/ /' orig/PICTLIST.TXT 
echo END >> orig/PICTLIST.TXT
cat orig/PICTLIST.TXT

rsync --delete -ha /SPC_Test/F3-base/base/SHAPEFILES/ base/SHAPEFILES/
ls -l base/SHAPEFILES/
cat base/SHAPEFILES/README 

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
