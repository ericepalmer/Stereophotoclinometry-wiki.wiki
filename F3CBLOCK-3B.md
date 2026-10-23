# F3CBLOCK-3B (Fix Correlation)
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/find_nofitP
find_nofitP > log/20cm/fitP-20cm-1.log
cat log/20cm/fitP-20cm-1.log

sh support/iterateEval.sh
cp evalOut.txt log/20cm/logResults-1.txt
cp evalImg.txt log/20cm/lowImg-1.txt
cp evalLow.txt log/20cm/low-1.txt
cp redo.txt log/20cm/redo-1.txt


mkdir log/20cm/PINNOOT-1/

cp *.INN *.OOT log/20cm/PINNOOT-1/

sh rem_script.b
rm TESTFILES/*
rm TESFILES1/*

date
exit

mv typescript typeLog/typescriptCor20

```
