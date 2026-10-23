# make_script.in
## Description
This input file lists the set landmarks or images intended for batch processing.

**make_script.in** is used by these script-makers:
- [make_scriptA](make_scriptA) - a script-maker for batch autoregistering new images
- [make_scriptAP](make_scriptAP) - a script-maker for batch autoregistering new images using parallel processing
- [make_scriptF](make_scriptF) - a script-maker for batch [lithos](lithos) processing
- [make_scriptP](make_scriptP) - a script-maker for batch standard iteration of landmarks using parallel processing
- [make_scriptR](make_scriptR) - a script-maker for batch registration of new images

Here is a sample **make_script.in** file used by [make_scriptA](make_scriptA), [make_scriptAP](make_scriptAP), and [make_scriptR](make_scriptR):

```
 P00045000450
 P00045000451
 P00045000452
END
```

 /!\ You must precede each image filename with a space when creating **make_script.in** files for these script-makers.

Here is a sample **make_script.in** file used by [make_scriptF](make_scriptF) and [make_scriptP](make_scriptP):

```
EE0001
EE0002
EE0003
END
```


 /!\ You must ***not*** precede each landmark filename with a space when creating **make_script.in** files for these script-makers.

----------

*(Compiled by DL)*

CategoryFiles  CategorySupportFiles
