# Test F3G - Navigation Error Sensitivity Test Procedure
## Directory Set-up and Image Ingest
[Test F3G Procedures Block-1A - TEST DIRECTORY SET-UP - ORIG](Test-F3G-Procedures-Block-1A---TEST-DIRECTORY-SET-UP---ORIG)<br>
log: log-typescript-Block-1A-TestDirSetUp-Orig<br>

[Test F3G Procedures Block-2A - INGEST IMAGES - TEST-SPECIFIC](Test-F3G-Procedures-Block-2A---INGEST-IMAGES---TEST-SPECIFIC)<br>
Block conducted on DS MapCam images - generic to F3G tests.<br>
log: log-typescript-Block-2A-IngestImages-TestSpecific

[Test F3G Procedures Block-3A - REGISTER IMAGES - BATCH](Test-F3G-Procedures-Block-3A---REGISTER-IMAGES---BATCH)<br>
Block conducted on 85 DS MapCam images - generic to F3G tests - which are contained in a 100m x 100m region centered on TAG Site 1.<br>
Images have been pre-registered. Re-registered via make_scriptR to ensure model update and correct registration.<br>
5 images did not auto-correlate at 20cm - all registered manually, until auto-correlation achieved.<br>
log: log-typescript-Block-3A-Register-Images-F3G-GenericImages

[Test F3G Procedures Block-4A - AUTOREGISTER IMAGES - BATCH](Test-F3G-Procedures-Block-4A---AUTOREGISTER-IMAGES---BATCH)<br>
Block conducted on 85 DS MapCam images - generic to F3G tests.<br>
log-typescript-Block-4A-Autoregister-Images-F3G-GenericMapCamImages

[Test F3G Procedures Block-5A - ITERATE LANDMARKS](Test-F3G-Procedures-Block-5A---ITERATE-LANDMARKS)
Iterate 53 landmarks contained in a 100m x 100m region centered on TAG Site 1.<br>
No problem lmrks.<br>
log-typescript-Block-5A-Iterate-Landmarks-PostRegistrationOfDSNavCamImages

Run residuals<br>
lmrks: HB0002, HB0003, HB0004, HC0001 worked on manually until correlation of images and overlap fit achieved<br>
Re-run residuals<br>
No problem lmrks<br>
Residuals output files logged<br>
log/log-residuals-postRegistrationofDSNavCamImagesAndIteration

### 20cm Tiling
[Test F3G Procedures Block-6B - TILE - BIGMAP](Test-F3G-Procedures-Block-6B---TILE---BIGMAP)<br>
16 new landmarks incorporating App, PS MapCam and PolyCam, and DS MapCam images.<br>
No uncorrelated images<br>
Images included: App, PS, MapCam and PolyCam, and DS MapCam<br>
log-typescript-Block-6B-Tile-Bigmap-F3G1-TILE20

[Test F3G Procedures Block-5A - ITERATE LANDMARKS](Test-F3G-Procedures-Block-5A---ITERATE-LANDMARKS)<br>
69 landmarks to iterate<br>
No problem lmrks<br>
log-typescript-Block-5A-Iterate-Landmarks-F3G1-Post20cmTiling

Run residuals<br>
No problem lmrks<br>
Residuals output files logged<br>
log/log-residuals-post20cmTilingAndIteration

### 10cm Tiling
[Test F3G Procedures Block-6B - TILE - BIGMAP](Test-F3G-Procedures-Block-6B---TILE---BIGMAP)<br>
64 new landmarks incorporating App Polycam, PS, DS MapCam and PolyCam images.<br>
No problem lmrks<br>
Images included: App, PS, DS MapCam and PolyCam<br>
log-typescript-Block-6B-Tile-Bigmap-F3G1-TILE10

[Test F3G Procedures Block-5A - ITERATE LANDMARKS](Test-F3G-Procedures-Block-5A---ITERATE-LANDMARKS)<br>
133 landmarks to iterate<br>
No problem lmrks<br>
log-typescript-Block-5A-Iterate-Landmarks-F3G1-Post10cmTiling

Run residuals<br>
No problem lmrks<br>
Residuals output files logged<br>
log/log-residuals-post10cmTilingAndIteration

[Test F3G Procedures Block 8A - GEOMETRY/RESIDUALS](Test-F3G-Procedures-Block-8A---GEOMETRY/RESIDUALS)<br>
Images added to 15 35cm lmrks which had fewer than 4 images.<br>
16 images had limbs but fewer than 3 lmrks - autoregistered to add lmrks or, where 3 lmrks not achieved, tucked.<br>
Run GEOMETRY, option2, to update the position of the spacecraft.

[Test F3G Procedures Block-5A - ITERATE LANDMARKS](Test-F3G-Procedures-Block-5A---ITERATE-LANDMARKS)<br>
Iterate 133 landmarks contained in a 100m x 100m region centered on TAG Site 1.<br>
log-typescript-Block-5A-Iterate-Landmarks-F3G1-Post10cmTilingAndGeometry


## Sub-Test F3G1
*Repeat the following for each sub-test.*

[Test F3G Procedures Block-1B - TEST DIRECTORY SET-UP - TEST](Test-F3G-Procedures-Block-1B---TEST-DIRECTORY-SET-UP---TEST)<br>
log: log-typescript-Block-1B-TestDirSetUp-Test-F3G1

[Test F3G Procedures Block-2B - INGEST IMAGES - SUB-TEST-SPECIFIC](Test-F3G-Procedures-Block-2B---INGEST-IMAGES---SUB-TEST-SPECIFIC)<br>
Conduct block on 57 DS PolyCam images - specific to F3G1 sub-test - which are contained in a 100m x 10mm region centered on TAG site 1.<br>
log: log-typescript-Block-2B-IngestImages-SubTestSpecific-F3G1

[Test F3G Procedures Block-9 - CAPTURE SCOBJ](Test-F3G-Procedures-Block-9---CAPTURE-SCOBJ)<br>
log: log-typescript-Block-9-CaptureSCOBJ-F3G1-1_nominal

[Test F3G Procedures Block-3A - REGISTER IMAGES - BATCH](Test-F3G-Procedures-Block-3A---REGISTER-IMAGES---BATCH)<br>
Conduct block on 57 DS PolyCam images - specific to F3G1 sub-test - which are contained in a 100m x 100m region centered on TAG Site 1.<br>
Images have been pre-registered. Re-register via make_scriptR to ensure model updated and images correctly registered.<br>
log: log-typescript-Block-3A-Register-Images-F3G1-Images

[Test F3G Procedures Block-9 - CAPTURE SCOBJ](Test-F3G-Procedures-Block-9---CAPTURE-SCOBJ)<br>
log: log-typescript-Block-9-CaptureSCOBJ-F3G1-2_registered

### 5cm Tiling
[Test F3G Procedures Block-6B - TILE - BIGMAP](Test-F3G-Procedures-Block-6B---TILE---BIGMAP)<br>
225 new landmarks incorporating PS, and DS PolyCam images.<br>
log-typescript-Block-6B-Tile-Bigmap-F3G1-TILE05

[Test F3G Procedures Block-9 - CAPTURE SCOBJ](Test-F3G-Procedures-Block-9---CAPTURE-SCOBJ)<br>
log: log-typescript-Block-9-CaptureSCOBJ-F3G1-3_post5cmTile

[Test F3G Procedures Block-5A - ITERATE LANDMARKS](Test-F3G-Procedures-Block-5A---ITERATE-LANDMARKS)<br>
Iterate 358 landmarks contained in a 100m x 100m region centered on TAG Site 1.<br>
log-typescript-Block-5A-Iterate-Landmarks-F3G1-Post5cmTiling

[Test F3G Procedures Block-9 - CAPTURE SCOBJ](Test-F3G-Procedures-Block-9---CAPTURE-SCOBJ)<br>
log: log-typescript-Block-9-CaptureSCOBJ-F3G1-4_post5cmIteration

### Clean
[Block 7B - Clean Bigmap](Block-7B---Clean-Bigmap)<br>
Achieve tiled State.<br>
Achieve correlated state. <br>
Achieve imaged state. <br>
Achieve fitted state. <br>

[Test F3G Procedures Block 8A - GEOMETRY/RESIDUALS](Test-F3G-Procedures-Block-8A---GEOMETRY/RESIDUALS)<br>
log: log-typescript-Block-8A-ResidualsGeometry-F3G1-post05cmTile

[Test F3G Procedures Block-5A - ITERATE LANDMARKS](Test-F3G-Procedures-Block-5A---ITERATE-LANDMARKS)<br>
Iterate 358 landmarks contained in a 100m x 100m region centered on TAG Site 1.<br>
log-typescript-Block-5A-Iterate-Landmarks-F3G1-Post05cmTilingANDgeometry

Achieve geometric state. <br>
Achieve residualed state.<br>
Achieve re-tiled state.<br>
Achieve sigma'ed state.

[Test F3G Procedures Block-9 - CAPTURE SCOBJ](Test-F3G-Procedures-Block-9---CAPTURE-SCOBJ)<br>
log: log-typescript-Block-9-CaptureSCOBJ-F3G1-7_final
