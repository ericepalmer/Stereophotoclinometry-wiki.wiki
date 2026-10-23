# Picture status
([lithos](lithos) **Main Menu Option P. Picture status**)

## Description
This Main Menu option allows you to change how the picture is used by SPC.

### Submenu
When you enter **Option P. Picture status** from the Main Menu, you will see this prompt and submenu:

```
Main Menu: Q 0123O IUCRSG NVAMBX DEPL FZH? p
 >p
 Input 12-character picture name.
P3T11L2H0201

 0. No change
 1. Tuck it away
 2. Ignore image in Vlm
```

**Input 12-character picture name** - Input the picture name.

**0. No change** - Returns to Main Menu.

**1. Tuck it away** - Use this to either tuck or untuck a picture.  Tucking a picture strips all the landmark information from the SUMFILE and flags it with "!" in PICTLIST.TXT so [lithos](lithos) will ignore it when introducing new images. 


**2. Ignore image in Vlm:** - Flags an image so that it will not participate in the determination of the landmark position Vlm (i.e., a "v1"), but will contribute to the determination of topography through its brightness variations. 

----------

(Compiled by JRW)
