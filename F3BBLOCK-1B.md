# F3BBLOCK-1B (Test Setup)
### Adapted from DL
```

cd /SPC_Test/F3B-Number/
script
date
pwd
ls -l

cp -va img_gen/F3Bv3/IMAGEFILES/* base/IMAGEFILES/

cp -va img_gen/F3Bv3/testNOMSUM/NOM/* orig/NOMINALS/

cp -va img_gen/F3Bv3/testNOMSUM/REGSUM/* orig/SUMFILES/

rsync --delete -hapvP orig/ test/
cd test/

mkdir log

ln -s ../PICTLIST-B1.TXT PICTLIST.TXT
cat PICTLIST.TXT

ls -l
cd ..

date
exit

mv typescript typeLog/typescriptTestSetup

```
