

![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0001-00.png)


Joint Quality Management in the Supply Chain 

# Automotive SPICE<sup>®</sup> 

Process Reference Model Process Assessment Model 

Version 4.1 

**Title:** Automotive SPICE<sup>®</sup> Process Assessment / Reference Model **Author(s):** VDA Working Group 13 **Version:** 4.1 **Date:** 2026-08-24 **Status:** Released 





![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0002-00.png)



![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0002-01.png)


## **Copyright notice** 

This document is a revision of the Automotive SPICE<sup>®</sup> process assessment model and process reference model 4.1, which has been developed by the Working Group 13 of the Quality Management Center (QMC) in the German Association of the Automotive Industry. 

This document reproduces relevant material from: 

- **ISO/IEC 33020:2019** 

Information technology -- Process assessment -- Process measurement framework for assessment of process capability 

**ISO/IEC 33020:2019** provides the following copyright release statement: 

_‘Users of this International Standard may reproduce subclauses 5.2, 5.3, 5.4 and 5.6 as part of any process assessment model or maturity model so that it can be used for its intended purpose.’_ 

- **ISO/IEC 15504-5:2006** 

   - Information Technology – Process assessment – Part 5: An exemplar Process Assessment Model 

**ISO/IEC 15504-5:2006** provides the following copyright release statement: 

_‘Users of this part of ISO/IEC 15504 may freely reproduce the detailed descriptions contained in the exemplar assessment model as part of any tool or other material to support the performance of process assessments, so that it can be used for its intended purpose.’_ 

Relevant material from one of the mentioned standards is incorporated under the copyright release notice. 

## **Acknowledgement** 

The VDA, the VDA QMC and the Project Group 13 explicitly acknowledge the high-quality work carried out by the members of the intacs<sup>®</sup> working groups. We would like to thank all involved people who have contributed to the development and publication of Automotive SPICE<sup>®</sup> . 

## **Derivative works** 

You may not alter, transform, or build upon this work without the prior consent of the VDA Quality Management Center. Such consent may be given provided ISO copyright is not infringed. 

The detailed descriptions contained in this document may be incorporated as part of any tool or other material to support the performance of process assessments, so that this process assessment model can be used for its intended purpose, provided that any such material is not offered for sale. 

All distribution of derivative works shall be made at no cost to the recipient. 

## **Document distribution** 

The Automotive SPICE<sup>®</sup> process assessment model may only be obtained by download from the <u>www.vda-qmc.de web site. It is not permitted for the recipient to further distribute the document.</u> 

## **Change requests** 

Any problems or change requests should be reported through the defined mechanism at the <u>www.vda-qmc.de</u> web site. 

> © VDA Quality Management Center 











## **Trademark notice** 

Automotive SPICE<sup>®</sup> is a registered trademark of the Verband der Automobilindustrie e.V. (VDA) For further information about Automotive SPICE<sup>®</sup> visit www.vda-qmc.de. 

## **Document history** 

|Version|Date|By|Notes|
|---|---|---|---|
|2.0|2005-05-04|AutoSIG / SUG|DRAFT RELEASE,pendingfinal editorial review|
|2.1|2005-06-24|AutoSIG / SUG|Editorial review comments implemented Updated to reflect changes in FDIS 15504-5|
|2.2|2005-08-21|AutoSIG / SUG|Final checks implemented: FORMAL RELEASE|
|2.3|2007-05-05|AutoSIG / SUG|Revision followingCCB: FORMAL RELEASE|
|2.4|2008-08-01|AutoSIG / SUG|Revision followingCCB: FORMAL RELEASE|
|2.5|2010-05-10|AutoSIG / SUG|Revision followingCCB: FORMAL RELEASE|
|3.0|2015-07-16|VDA QMC WG13|Changes: See release notes|
|3.1|2017-11-01|VDA QMC WG13|Changes: See www.automotivespice.com|
|**4.0**|**2023-10-20**|**VDA QMC WG13**|**Complete revision of PAM**|
|4.1|2026-08-24|VDA QMC WG13|Removal of MLE.2 BP5; editorial changes based on feedback from community|



© VDA Quality Management Center 











|**Table of contents**|
|---|
|Copyright notice .............................................................................................................................. 2|
|Acknowledgement ........................................................................................................................... 2|
|Derivative works.............................................................................................................................. 2|
|Document distribution ..................................................................................................................... 2|
|Change requests............................................................................................................................. 2|
|Trademark notice ............................................................................................................................ 3|
|Document history ............................................................................................................................ 3|
|Table of contents ............................................................................................................................ 4|
|List of Figures ................................................................................................................................. 6|
|List of Tables .................................................................................................................................. 6|
|1. Introduction .............................................................................................................................. 7|
|1.1. Scope .............................................................................................................................. 7|
| 1.2. Terminology ..................................................................................................................... 8|
|1.3. Abbreviations ................................................................................................................. 11|
|2. Statement of compliance........................................................................................................ 12|
|3. Process capability determination ............................................................................................ 13|
|3.1. Process reference model ............................................................................................... 14|
|3.1.1. Primary processes category ................................................................................... 14|
|3.1.2. Supporting processes category .............................................................................. 16|
|3.1.3. Organizational processes category ........................................................................ 16|
|3.2. Measurement framework ............................................................................................... 17|
|3.2.1. Process capability levels and process attributes .................................................... 17|
|3.2.2. Process attribute rating .......................................................................................... 18|
|3.2.3. Rating and aggregation method ............................................................................. 20|
|3.2.4. Process capability level model ............................................................................... 22|
|3.3. Process assessment model ........................................................................................... 23|
|3.3.1. Assessment indicators ........................................................................................... 23|
|3.3.2. Understanding information Items and work products .............................................. 24|
| 3.3.3. Understanding the level of abstraction of a PAM .................................................... 25|
|3.3.4. Why a PRM and PAM are not a lifecycle model or development process blueprint 26|
|4. Process reference model and performance indicators (Level 1) ............................................. 28|
|4.1. Acquisition process group (ACQ) ................................................................................... 29|
|4.1.1. ACQ.4 Supplier Monitoring .................................................................................... 29|
|4.2. Supply process group (SPL) .......................................................................................... 30|
|4.2.1. SPL.2 Product Release .......................................................................................... 30|
|4.3. System Engineering process group (SYS) ..................................................................... 33|
|4.3.1. SYS.1 Requirements Elicitation ............................................................................. 33|
| 4.3.2. SYS.2 System Requirements Analysis................................................................... 35|
|4.3.3. SYS.3 System Architectural Design ....................................................................... 37|
| 4.3.4. SYS.4 System Integration and Integration Verification ........................................... 39|
|4.3.5. SYS.5 System Verification ..................................................................................... 42|
|4.4. Software Engineering process group (SWE) .................................................................. 44|



© VDA Quality Management Center 











|4.4.1.|SWE.1 Software Requirements Analysis ............................................................... 44|
|---|---|
|4.4.2.|SWE.2 Software Architectural Design .................................................................... 46|
|4.4.3.| SWE.3 Software Detailed Design and Unit Construction ........................................ 48|
|4.4.4.|SWE.4 Software Unit Verification ........................................................................... 50|
|4.4.5.|SWE.5 Software Component Verification and Integration Verification .................... 52|
|4.4.6.|SWE.6 Software Verification .................................................................................. 55|
|4.5. V|alidation process group (VAL) ..................................................................................... 58|
|4.5.1.|VAL.1 Validation .................................................................................................... 58|
|4.6. M|achine Learning Engineering process group (MLE) .................................................... 61|
|4.6.1.|MLE.1 Machine Learning Requirements Analysis .................................................. 61|
|4.6.2.|MLE.2 Machine Learning Architecture ................................................................... 63|
|4.6.3.|MLE.3 Machine Learning Training ......................................................................... 65|
|4.6.4.|MLE.4 Machine Learning Model Testing ................................................................ 67|
|4.7. H|ardware Engineering process group (HWE) ................................................................ 70|
|4.7.1.|HWE.1 Hardware Requirements Analysis .............................................................. 70|
|4.7.2.|HWE.2 Hardware Design ....................................................................................... 72|
|4.7.3.|HWE.3 Verification against Hardware Design ........................................................ 74|
|4.7.4.|HWE.4 Verification against Hardware Requirements ............................................. 76|
|4.8. S|upporting process group (SUP) ................................................................................... 79|
|4.8.1.|SUP.1 Quality Assurance....................................................................................... 79|
|4.8.2.|SUP.8 Configuration Management ......................................................................... 81|
|4.8.3.|SUP.9 Problem Resolution Management ............................................................... 83|
|4.8.4.|SUP.10 Change Request Management ................................................................. 85|
|4.8.5.|SUP.11 Machine Learning Data Management ....................................................... 87|
|4.9. M|anagement process group (MAN) ............................................................................... 89|
|4.9.1.|MAN.3 Project Management .................................................................................. 89|
|4.9.2.|MAN.5 Risk Management ...................................................................................... 91|
|4.9.3.|MAN.6 Measurement ............................................................................................. 93|
|4.10. Pr|ocess Improvement process group (PIM) ................................................................... 95|
|4.10.1.|PIM.3 Process Improvement .................................................................................. 95|
|4.11. R|euse process group (REU) .......................................................................................... 97|
|4.11.1.|REU.2 Reuse of Products ...................................................................................... 97|
|5. Proces|s capability levels and process attributes .................................................................... 99|
|5.1. Pr|ocess capability level 0: Incomplete process .............................................................. 99|
|5.2. Pr|ocess capability Level 1: Performed process ........................................................... 100|
|5.2.1.|PA 1.1 Process performance process attribute .................................................... 100|
|5.3. Pr|ocess capability Level 2: Managed process ............................................................. 100|
|5.3.1.|PA 2.1 Process performance management process attribute ............................... 101|
|5.3.2.| PA 2.2 Work product management process attribute ........................................... 104|
|5.4. Pr|ocess capability Level 3: Established process .......................................................... 106|
|5.4.1.|PA 3.1 Process definition process attribute .......................................................... 106|
|5.4.2.| PA 3.2 Process deployment process attribute ...................................................... 108|
|5.5. Pr|ocess capability Level 4: Predictable process .......................................................... 110|
|5.5.1.|PA 4.1 Quantitative analysis process attribute ..................................................... 110|
|5.5.2.|PA 4.2 Quantitative control process attribute ....................................................... 112|



© VDA Quality Management Center 











|5.6. Process capability Level 5: Innovating process ............................................................ 114|
|---|
|5.6.1. PA 5.1 Process innovation process attribute ........................................................ 114|
|5.6.2. PA 5.2 Process innovation implementation process attribute ............................... 116|
|Annex A Conformity statements ............................................................................................. 118|
|Annex A.1 Introduction ...................................................................................................... 118|
|Annex A.2 Conformance to the requirements for process reference models ..................... 118|
|Annex A.3 Conformance to the requirements for process assessment models ................. 119|
|Annex A.4 Conformance to the requirements for measurement frameworks ..................... 121|
|Annex B Information Item Characteristics .............................................................................. 122|
|Annex C Key concepts ........................................................................................................... 153|
|Annex C.1 The "Plug-in" concept ....................................................................................... 153|
|Annex C.2 Integration of Machine Learning Engineering Processes .................................. 154|
|Annex C.3 Example of an ML Architecture ........................................................................ 156|
|Annex C.4 Traceability and consistency ............................................................................ 157|
|Annex D Reference standards ............................................................................................... 159|



|**List of Figures**|
|---|
|Figure 1 — Process assessment model relationship ..................................................................... 13 |
|Figure 2 — Automotive SPICE<sup>®</sup>process reference model - Overview........................................... 14|
|Figure 3 — Possible levels of abstraction for the term "process" ................................................... 26|
|Figure 4 — Performing a process assessment for determining process capability ........................ 27|
|Figure 5 — Annex C.1: The "Plug-in" concept ............................................................................. 153|
|Figure 6 — Annex C.3: Integration of MLE Processes ................................................................ 154|
|Figure 7 — Annex C.3: Interdependencies within MLE and SUP.11 ........................................... 155|
|Figure 8 — Annex C.4: Example of an ML Architecture .............................................................. 156|
|Figure 9 — Annex C.4: Consistency and traceability between system and software work products ................................................................................................................................................... 157|
|Figure 10 — Annex C.4: Consistency and traceability between system and hardware work products ................................................................................................................................................... 157|
|Figure 11 — Annex C.4: Consistency and traceability between ML work products ...................... 158|



|**List of Tables**|
|---|
|Table 1 — Terminology ................................................................................................................. 11|
|Table 2 — Abbreviation List .......................................................................................................... 11|
|Table 3 — Process capability levels .............................................................................................. 17|
|Table 4 — Process attributes ........................................................................................................ 18|
|Table 5 — Rating scale ................................................................................................................. 19|
|Table 6 — Rating scale percentage values ................................................................................... 19|
|Table 7 — Refinement of rating scale ........................................................................................... 19|
|Table 8 — Refined rating scale percentage values ....................................................................... 19|
|Table 9 — Capability levels and corresponding process attribute ratings ...................................... 22|
|Table 10 — Template for the process description ......................................................................... 28|
|Table 11 — Template for the process description ......................................................................... 99|
|Table B.1 — Structure of information item characteristics (IIC) table........................................... 122|
|Table B.2 — Information Item Characteristics ............................................................................. 152|
|Table D.1 — Referenced standards ............................................................................................ 159|



> © VDA Quality Management Center 











