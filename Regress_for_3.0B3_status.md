Running for version 3.0B3.  I'm using this to track the status of the regression for each of the modules.  Some links are not current (they are old and should be removed).  The status will be documented TBD.





## 3.0B3 General Differences
- The testing scripts were built as case-insenstive, which hadn't been a problem because the systems we ran on were all case insensitive.  However, ormacsrv2 - the testing machine - is case sensitive.  
   - ln -s RESIDUALS residuals
   - ln -s GEOMETRY geometry
   - ln -s Display display
   - ln -s EXPORT export
   - ln -s IMPORT import

 

- [Test_Procedures](Test_Procedures)

-----
# Modules
## Bennu specific Setup
- 1.1 res_process_img
 Deprecated 

- 1.2 PolyCam process_fits
 Deprecated 

- 1.3 NavCam process_fits
 Deprecated 


| process-01 | SOR.5001 | Keyword |
| --- | --- | --- |
| process-02 P | SOR.5002 | Keyword |
| process-02 M | SOR.5002 | Keyword |
| process-03 N | SOR.5003 | Dark |
| process-03 P | SOR.5003 | Dark |
| process-03 M | SOR.5003 | Dark |

| process-04 N | SOR.5004 | Crop |
| --- | --- | --- |
| process-04 P | SOR.5004 | Crop |
| process-04 M | SOR.5004 | Crop |

| process-05 N | SOR.5005 | Flat |
| --- | --- | --- |
| process-05 P | SOR.5005 | Flat |
| process-05 M | SOR.5005 | Flat |


-----
# Dawn
## Dawn-base
- Bring in images and update
- 7.1 res_make_sumfiles
- 7.2 res_make_pictlistX

- 7.3 res_pole (Long lunch, large change)


## Dawn-partial
| 2.3 Register | res_register | Pass |
| --- | --- | --- |
| 2.4 Dynamics  (large output) | res_dynamics | Pass |
| 2.6 Coverage_p (get lunch) | res_dynamics | Pass |
| 2.11 Blemishes | res_blemishes | Pass |

- Autoregister sequence

| 2.7 Autoregister | res_autoregister | Pass |
| --- | --- | --- |
| 2.5 Make_list | res_make_list | Pass |


- Batch autoregister sequence
| 2.8 Make_scriptA prep | res_make_scriptA | Pass |
| --- | --- | --- |
| 2.12 Make_scriptA run | res_do_make_scriptA | Pass |

- Batch parallel autoregister

| 2.9 Make_scriptAP prep | res_make_scriptAP | Pass |
| --- | --- | --- |
| 2.13 Make_scriptAP run | res_do_make_scriptAP | Pass |

- Batch Register
| 2.10 Make_scriptR prep | res_make_scriptR | Pass |
| --- | --- | --- |
| 2.14 Make_scriptR run (Data do not support batch mode) | res_make_scriptR | N/A |


## Dawn-image
This state has several LAMO images ingested into the system.  There are no new landmarks.  The shape model is well defined and stable.  There are no specific bigmaps for the test region.

| 3.1 Lithos Create | res_lithos_create | Pass |
| --- | --- | --- |
| 3.2 Bigmap | res_bigmap | Pass - updated helper app - view_map_rgb |
| 3.3 Showmap | res_showmap | Pass |
| 3.4 SpheremapB (Get some coffee) | res_spheremapB - | Pass |
| 3.5 Display | res_display | Pass |
| 3.6 Make_tilefile | res_make_tilefile | Pass |
| 3.10 Lithos tuck | res_lithos_tuck | Pass |
| 3.11 BigmapL | res_bigmapL | Pass |
| 3.12 Make_tiles | res_maketiles | Pass |
| 3.13 Make_tilesP | res_maketilesP | Pass |


## Dawn-land
This state has a single landmark defined, TEST01.  It is in the center of our testing region, based to show details of the pits within Marcia crater.  It has HAMO and LAMO images already connected to the landmark and aligned.  No overlaps or updated topography.  Heights are from an existing bigmap.

Notes:  lithos update is done for most lithos commands.  It will not be explicitly tested because saving the data is required for most of the tests.



| 4.1 Lithos Delete | res_lithos_delete | Pass |
| --- | --- | --- |
| 4.2 Lithos Find Images | res_lithos_find_images | Pass |
| 4.3 Lithos Change Resolution | res_lithos_change_resolution | Pass |
| 4.4 Lithos Build Template | res_lithos_build_template | Pass |
| 4.7 Lithos Exclude By Correlation | [res_lithos_exclude_by_correlation](res_lithos_exclude_by_correlation) | Pass |
| 4.8 Lithos Exclude Automatically | res_lithos_exclude_automatically | Pass |
| 4.9 Lithos Manual Exclude | res_lithos_manual_exclude | Pass |
| 4.10 Lithos No Exclude | res_lithos_no_exclude | Pass |
| 4.11 Lithos Heights From Map | res_lithos_heights_from_map | Pass |
| 4.12 Lithos Heights From Shape | res_lithos_heights_from_shape | Pass |
| 4.13 Lithos Normal From Height | res_lithos_normal_from_height | Pass |
| 4.14 Lithos Normal From Shape | res_lithos_normal_from_shape | Pass |
| 4.16 Map Coverage | res_map_coverage | Pass) |
| 4.17 Lithos Overlaps | res_lithos_overlaps | Pass |
| 4.18 Lithos Build Terrain | [res_lithos_build_terrain](res_lithos_build_terrain) | Pass |
| 4.19 Lithos Complex Overlap | res_lithos_complex_overlap | Pass |


- Shift - These are paired in sequence
| 4.5 Lithos Manually Shift | res_lithos_manually_shift | Pass |
| --- | --- | --- |
| 4.6 Lithos Auto Correlate | [res_lithos_auto_correlate](res_lithos_auto_correlate) | Pass |
| 4.* Lithos Compute SCOBJ "V1" |  |  |

## Dawn-land360
This contains 361 maplets that tiles REFMAP.  It only has the processing done for doing the batch tiling procedures. The goal for this stage is developing mature topography.

| 5.1 Duplicates | res_duplicates | Pass |
| --- | --- | --- |
| 5.2 Make_lmrklistX | res_make_lmrklistx | Pass |

- Do parallel processing - LONG (1/2 day)
| 5.3 Make_scriptP | res_make_scriptP | Pass |
| --- | --- | --- |
| 5.4 LITHOSP | res_lithosP | Pass |
| 5.5 find_nofitP | res_find_nofitP | Pass |

- Work on export/import - LONG (1/2 day)
| 5.7 Export | res_export | Pass |
| --- | --- | --- |
| 5.8 Import | res_import | Pass |
| 5.9 make_scriptF | res_make_scriptF | Pass |
| 5.10 run_script from make_scriptF | [run_make_scriptF](run_make_scriptF) | Pass - run_script.b differ w/ random code |
| 5.11 find_nofit | res_find_nofit | Pass |

- Group for doing tiles - LONG (1/2 day)
| 5.12 make_scriptT | res_make_scriptT | Pass |
| --- | --- | --- |
| 5.13 run_script from make_scriptT | [run_make_scriptT](run_make_scriptT) | Pass |
| 5.14 find_nofitT | res_find_nofitT | Pass |

## Dawn-Topo
This contains a full suite of tiles for REFMAP (360 maplets).  It has been well processed and has fully developed topography.

- Making shape files

| 6.2 Dumber (yes, do this one first) | res_dumber | Pass |
| --- | --- | --- |
| 6.1 Densify - (Get lunch) | res_densify | Pass |
| 6.10 DensifyA - (Get lunch) | res_densifyA | <Fail> |
| 6.9 Dumber with A | res_dumber_with_A | < Fail > |
| 6.4 Geometry (large changes) | res_geometry | Pass |
| 6.5 Residuals | res_residuals | Pass |
| 6.7 Shape_info | res_shape_info | Pass |


== Other

| 6.6 Regres | res_regres | ----- |
| --- | --- | --- |
