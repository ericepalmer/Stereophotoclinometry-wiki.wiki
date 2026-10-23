# make_pictlistX
| Category ? | Version 3.0 |
| --- | --- |

## Description
The executable **make_pictlistX** creates the file [PICTLISTX.TXT](PICTLISTX.TXT). This routine is useful because it extracts necessary information from all the sumfiles so that potentially thousands of files do not have to be opened in order to determine whether a maplet is visible in an image by the lithos program. In other words, [lithos](lithos) will use the images listed in [PICTLISTX.TXT](PICTLISTX.TXT) before [PICTLIST.TXT](PICTLIST.TXT) if [PICTLISTX.TXT](PICTLISTX.TXT) is present in the working directory. [PICTLISTX.TXT](PICTLISTX.TXT) will be loaded faster in [lithos](lithos) than PICTLIST.TXT because PICTLISTX.TXT lists the pictures that have precomputed data, which [lithos](lithos) uses.


## Input Files
- [PICTLIST.TXT](PICTLIST.TXT)

 ```
> make_pictlistX
```

## Output
- [PICTLISTX.TXT](PICTLISTX.TXT)
----------
Compiled by KD
