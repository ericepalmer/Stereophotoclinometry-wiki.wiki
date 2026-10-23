[Test_Files](Test_Files)

# Overview
5.9 Generates the scripts needed to import maplets

Output will be exact (diff)


# Input
Set up a map that shows what needs to be done (everything)
```
./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*

cp ../support/Fimport.seed make_scriptF.seed
/usr/local/bin2/make_scriptF
```

This is done to run it 
```
./run_script.b 
/usr/local/bin2/find_nofit
```





# Output
- file.INN - for each new maplet 
{{{
}}}
