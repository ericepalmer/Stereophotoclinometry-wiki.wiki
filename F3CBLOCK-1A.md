# F3CBLOCK-1A (Clean Setup)
### Adapted from DL
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

rsync -hapvP ../F3-base/orig .
rsync -hapvP ../F3-base/base .
mv base/IMAGEFILES/README base/
rsync -hapvP ../F3-base/ORex .

cd orig/
rm PICTLIST.TXT
rm DATA
ln -s ../ORex/DATA DATA
cd ..

ls -l orig/
ls -l base/SHAPEFILES/

date
exit

mv typescript typeLog/typescriptCleanSetup

```
