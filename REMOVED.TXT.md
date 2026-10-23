# REMOVED.TXT
## Description
This text file lists landmarks that were eliminated from at least one picture for one of these reasons following [register](register), [autoregister](autoregister-alt1), or [autoregisterP](autoregisterP)  batch processing:
- low correlation
- no correlation

The batch processes initiated by [make_scriptR](make_scriptR), [make_scriptA](make_scriptA), and [make_scriptAP](make_scriptAP) produce output files PICNM.OOT.  These outputs are basically listings of the [register](register), [autoregister](autoregister-alt1), or [autoregisterP](autoregisterP) standard output for each input picture.  [find_nofit](find_nofit) searches these output files for each picture listed in the [make_script.in](make_script.in) file to identify pictures that may need further work. The following instances cause the picture to be listed in **REMOVED.TXT**:
```
cat PICNM.OOT - image not correlating with at least one maplet.
```

Here is a sample **REMOVED.TXT** file:
```
AA0001                <- maplet eliminated from an image for low or no correlation
AF0023
```

-----------

*(Compiled by DL)*

CategoryFiles  CategoryOutputFiles
