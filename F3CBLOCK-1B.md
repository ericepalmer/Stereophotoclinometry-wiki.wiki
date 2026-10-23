# F3CBLOCK-1B (Test Setup)
### Adapted from DL
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cp -va img_gen/F3Cv4/IMAGEFILES/* base/IMAGEFILES/

cp -va img_gen/F3Cv4/testNOMSUM/NOMINALS/* orig/NOMINALS/

cp -va img_gen/F3Cv4/testNOMSUM/REGSUM/* orig/SUMFILES/

rsync --delete -hapvP orig/ test/
cd test/

mkdir log

ln -s ../PICTLIST-C1.TXT PICTLIST.TXT
cat PICTLIST.TXT

ls -l
cd ..

date
exit

mv typescript typeLog/typescriptTestSetup

```
