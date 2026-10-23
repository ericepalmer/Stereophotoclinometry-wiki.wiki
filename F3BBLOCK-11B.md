# F3BBLOCK-11B (Fix Correlation)
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/find_nofitP
find_nofitP > log/5cm/fitP-5cm-1.log
cat log/5cm/fitP-5cm-1.log

sh support/iterateEval.sh
cp evalOut.txt log/5cm/logResults-1.txt
cp evalImg.txt log/5cm/lowImg-1.txt
cp evalRedo.txt log/5cm/redo-1.txt


mkdir log/5cm/PINNOOT-1/

cp *.INN *.OOT log/5cm/PINNOOT-1/

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

date
exit

mv typescript typeLog/typescriptCor5

```
