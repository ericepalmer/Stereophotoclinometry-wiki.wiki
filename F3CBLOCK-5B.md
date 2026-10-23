# F3CBLOCK-5B (Fix Correlation)
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/find_nofitP
find_nofitP > log/10cm/fitP-10cm-1.log
cat log/10cm/fitP-10cm-1.log

sh support/iterateEval.sh
cp evalOut.txt log/10cm/logResults-1.txt
cp evalImg.txt log/10cm/lowImg-1.txt
cp evalLow.txt log/10cm/low-1.txt
cp redo.txt log/10cm/redo-1.txt


mkdir log/10cm/PINNOOT-1/

cp *.INN *.OOT log/10cm/PINNOOT-1/

sh rem_script.b
rm TESTFILES/*
rm TESFILES1/*

date
exit

mv typescript typeLog/typescriptCor10a

```
