
**Internal** 

INTERNAL & PARTNERS 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0001-02.png)


**Joint Quality Management in the Supply Chain** 

**Automotive SPICE**<sup>**®**</sup> Guidelines 

**Process assessment using the Automotive SPICE**<sup>**®**</sup> **PAM 4.1** 

- 3<sup>rd</sup> revised edition, March 2026 Online-Download-Document 

I 

MAHLE internal restricted (CL2) 

**PUBLIC** 







# **Automotive SPICE**<sup>**®**</sup> **Guidelines** 

**Process assessment using the Automotive SPICE**<sup>**®**</sup> **PAM 4.1** 

- 3<sup>rd</sup> revised edition, March 2026 

Verband der Automobilindustrie e.V. (VDA) German Association of the Automotive Industry (VDA) Online-Download-Document 




### **Non-binding VDA recommendation** 

The German Association of the Automotive Industry (VDA) recommends that its members apply the following VDA volume when introducing and maintaining quality management systems. 

#### **Exclusion of liability** 

This VDA volume reflects the technical procedures known at the time of its respective edition. The contents therefore represent the knowledge and views of the authors at the time of publication. Although the information has been prepared with the greatest possible care, no claim is made for factual accuracy, completeness, and/or timeliness; in particular, this publication cannot take into account the specific circumstances of individual cases. Use of the information is therefore at the reader’s own responsibility. Applying the VDA recommendations does not relieve anyone of responsibility for their own actions; all act on their own responsibility. 

Liability for the content and application of this VDA publication and for the persons involved in preparing the VDA recommendations is excluded. Anyone who encounters inaccuracies or the possibility of misinterpretation when reading or applying these VDA recommendations is requested to inform the VDA immediately, so that any deficiencies can be corrected. 

#### **Copyright** 

This publication is protected by copyright. Any use beyond the narrow limits of copyright law is not permitted without the consent of the VDA and punishable by law. This applies especially to reproductions, translations, microfilming, and storage and processing in electronic systems. 

#### **Translations** 

The English document is the original. In the event of interpretive questions in other language versions, the English version shall be referred to as the original. This publication will also appear in other languages. The current version can be obtained from VDA QMC. 

#### **Trademark** 

Automotive SPICE<sup>®</sup> is a registered trademark of the Verband der Automobilindustrie e. V. (VDA). For further information about Automotive SPICE<sup>**®**</sup> visit <u>www.vda-qmc.de.</u> 





Copyright 2026 by Verband der Automobilindustrie e. V. (VDA) Qualitätsmanagement-Center (QMC) 10117 Berlin, Behrenstrasse 35 Germany www.vda-qmc.de 





#### **Preface** 

Market demands require permanent innovations with increasing complexity within reliable time frames. It is essential to continually improve the development processes and methods for product creation and ensure that stakeholder quality expectations are met. 

The VDA reworked the existing Automotive SPICE<sup>**®**</sup> Guidelines version 1.0 based on the Process Assessment Model Automotive SPICE<sup>**®**</sup> 4.0 released in conjunction with this Blue-Gold-Book. This was made to take appropriate steps to improve the quality and comparability of assessment results. 

Major improvements are made regarding addition of new domains like Hardware Development and Machine Learning. The rating guidelines are provided for all processes in the process assessment model and a new recommended scope for assessments has been determined. 

The Blue-Gold-Book “Automotive SPICE<sup>®</sup> for Cybersecurity” of 2021 remains a separate document. 

The “Automotive SPICE<sup>®</sup> Process Assessment Model” is increasingly used within the global automotive industry for the objective evaluation of processes and the subsequent improvement of processes at a project and organization level. It shall not be misinterpreted as a development methodology. The objective in drawing up this document was to support the interpretation and application of the model for the automotive industry and provide guidance and recommendations to increase the comparability of assessments results. 

This document is aimed to support a mature and sustainable development within the automotive industry. 





## Content 

|**List of F**|**igures**|**13**|
|---|---|---|
|**List of T**|**ables**|**15**|
|**Terms a**|**nd Glossary**|**16**|
|**Introduc**|**tion**|**21**|
|**Docume**|**nt Scope**|**23**|
|**Relation**|**to ISO/IEC 330xx Series**|**24**|
|**Relation**|**to Automotive SPICE**<sup>**®**</sup>|**24**|
|**Part 1: I**|**nterpretation and Rating Guidelines**|**26**|
|**1** **App**|**lication of Interpretation and Rating Guidelines**|**26**|
|**1.1** **Ove**|**rview**|26|
|**1.2** **Ass**|**essment purpose**|27|
|**1.3** **Defi**|**ning the assessment scope**|28|
|1.3.1|Defining the boundaries of the organizational unit|28|
|1.3.2|Defining the processes to be included|28|
|1.3.3|Defining the target capability level for each process|31|
|1.3.4|Defining the process context in the assessment scop|e 31|
|1.3.5|Defining instances when setting up the assessment scope|32|
|**1.4** **Gen**|**eral rating practice**|35|
|1.4.1|Rating of process attributes|35|
|1.4.2|Independent rating of processes|36|
|1.4.3|Sampling of work products for rating|37|
|1.4.4|Aggregation of process attribute ratings|39|
|**1.5** **Sem**|**antics and application of rating rules**|42|
|1.5.1|Objective|42|
|1.5.2|Rule semantics|42|
|1.5.3|Rating rule formulation patterns|43|
|1.5.4|Further instructions for the application of rating rules|44|







|**2** **Key**|**Concepts and Overall Guidelines**|**45**|
|---|---|---|
|**2.1** **No p**|**roduction or construction processes**|45|
|**2.2** **No p**|**rocurement process**|45|
|**2.3** **Spec**|**ific terms used in base practices**|46|
|2.3.1|Technical scope of the HWE processes|46|
|2.3.2|The scope of “system” in SYS.x|47|
|2.3.3|Requirements process oriented concepts|50|
|2.3.4|Consistency and traceability|55|
|2.3.5|“Communicate” base practice|60|
|2.3.6|Verification process-oriented concepts|61|
|2.3.7|No explicit notion of “specification” and “strategy” at level 1|62|
|2.3.8|Terminology – “Affected Party” (Level 1) vs. “Involved Party” (Level 2)| 63|
|2.3.9|No extra BP on evaluating alternative architectures|64|
|2.3.10|Terminology – “Measure” vs. “Metric”|64|
|2.3.11|"Agree" and "Summarize and Communicate"|65|
|2.3.12|"Element", "Component", and "Unit"|66|
|**2.4** **Soft** |**ware unit behavior and unit integration, component** **behavior, and software component-level verification** |67 |
|**2.5** **Appl**|**ication in specific environments**|74|
|2.5.1|Model-based development|74|
|2.5.2|Agile environments|77|
|2.5.3|Development external to the assessed project (DEX)|82|
|2.5.4|Application parameters|91|
|2.5.5|AI assistance in development|99|
|2.5.6|Maintenance |101|
|**3** **Rati**|**ng Guidelines on Process Performance (level 1)** |**110**|
|**3.1** **ACQ**|**.4 Supplier Monitoring** |110|
|3.1.1|General information |110|
|3.1.2|Rating rules within the process |111|
|3.1.3|Rating rules with other processes |111|







|**3.2** **SPL.2 Product Release**|113|
|---|---|
|3.2.1 General information|113|
|3.2.2 Rating rules within the process|113|
|3.2.3 Rating rules with other processes|114|
|**3.3** **SYS.1 Requirements Elicitation**|115|
|3.3.1 General information|115|
|3.3.2 Rating rules within the process|119|
|3.3.3 Rating rules with other processes at level 1|119|
|**3.4** **SYS.2 System Requirements Analysis**|120|
|3.4.1 General information|120|
|3.4.2 Rating rules within the process|122|
|3.4.3 Rating rules with other processes at level 1|125|
|**3.5** **SYS.3 System Architectural Design**|126|
|3.5.1 General information|126|
|3.5.2 Rating rules within the process|127|
|3.5.3 Rating rules with other processes at level 1|128|
|**3.6** **SYS.4 System Integration and Integration Verification**|129|
|3.6.1 General information|129|
|3.6.2 Rating rules within the process|130|
|3.6.3 Rating rules with other processes at level 1|131|
|**3.7** **SYS.5 System Verification**|132|
|3.7.1 General information|132|
|3.7.2 Rating rules within the process|132|
|3.7.3 Rating rules with other processes at level 1|133|
|**3.8** **SWE.1 Software Requirements Analysis**|134|
|3.8.1 General information|134|
|3.8.2 Rating rules within the process|135|
|3.8.3 Rating rules with other processes at level 1|140|
|**3.9** **SWE.2 Software Architectural Design**|141|
|3.9.1 General information|141|
|3.9.2 Rating rules within the process|143|
|3.9.3 Rating rules with other processes at level 1|144|







|**3.10** **SWE**|**.3 Software Detailed Design and Unit Construction**|145|
|---|---|---|
|3.10.1|General information|145|
|3.10.2|Rating rules within the process|152|
|3.10.3|Rating rules with other processes at level 1|154|
|**3.11** **SWE**|**.4 Software Unit Verification**|155|
|3.11.1|General information|155|
|3.11.2|Rating rules within the process|158|
|3.11.3|Rating rules with other processes at level 1|159|
|**3.12** **SWE**|**.5 Software Component Verification and Integration** **Verification**|160|
|3.12.1|General information|160|
|3.12.2|Rating rules within the process|160|
|3.12.3|Rating rules with other processes at level 1|161|
|**3.13** **SWE**|**.6 Software Verification**|162|
|3.13.1|General information|162|
|3.13.2|Rating rules within the process|162|
|3.13.3|Rating rules with other processes at level 1|163|
|**3.14** **VAL.**|**1 Validation**|164|
|3.14.1|General information|164|
|3.14.2|Rating rules within the process|165|
|3.14.3|Rating rules with other processes at level 1|166|
|**3.15** **MLE.**|**1 Machine Learning Requirements Analysis**|167|
|3.15.1|General information|167|
|3.15.2|Rating rules within the process|167|
|**3.16** **MLE.**|**2 Machine Learning Architecture**|169|
|3.16.1|General information|169|
|3.16.2|Rating rules within the process|169|
|**3.17** **MLE.**|**3 Machine Learning Training**|171|
|3.17.1|General information|171|
|3.17.2|Rating rules within the process|172|
|**3.18** **MLE.**|**4 Machine Learning Model Testing**|173|
|3.18.1|General information|173|







|3.18.2|Rating rules within the process|174|
|---|---|---|
|**3.19** **HWE**|**.1 Hardware Requirements Analysis**|175|
|3.19.1|General information|175|
|3.19.2|Rating rules within the process|175|
|3.19.3|Rating rules with other processes at level 1|178|
|**3.20** **HWE**|**.2 Hardware Design**|179|
|3.20.1|General information|179|
|3.20.2|Rating rules within the process|182|
|3.20.3|Rating rules with other processes at level 1|182|
|**3.21** **HWE**|**.3 Verification against Hardware Design**|183|
|3.21.1|General information|183|
|3.21.2|Rating rules within the process|186|
|3.21.3|Rating rules with other processes at level 1|187|
|**3.22** **HWE**|**.4 Verification against Hardware Requirements**|189|
|3.22.1|General information|189|
|3.22.2|Rating rules within the process|191|
|3.22.3|Rating rules with other processes at level 1|192|
|**3.23** **SUP.**|**1 Quality Assurance**|193|
|3.23.1|General Information|193|
|3.23.2|Rating rules within the process|193|
|**3.24** **SUP.**|**8 Configuration Management**|197|
|3.24.1|General information|197|
|3.24.2|Rating rules within the process|197|
|**3.25** **SUP.**|**9 Problem Resolution Management**|203|
|3.25.1|General information|203|
|3.25.2|Rating rules within the process|203|
|**3.26** **SUP.**|**10 Change Request Management**|208|
|3.26.1|General information|208|
|3.26.2|Rating rules within the process|208|
|**3.27** **SUP.**|**11 Machine Learning Data Management**|213|
|3.27.1|General information|213|
|3.27.2|Rating rules within the process|213|







|**3.28** **MAN**|**.3 Project Management**|215|
|---|---|---|
|3.28.1|General information|215|
|3.28.2|Rating rules within the process|216|
|3.28.3|Rating rules with other processes|221|
|**3.29** **MAN**|**.5 Risk Management**|223|
|3.29.1|General information|223|
|3.29.2|Rating rules within the process|223|
|3.29.3|Rating rules with other processes|226|
|**3.30** **MAN**|**.6 Measurement**|227|
|3.30.1|General information|227|
|3.30.2|Rating rules within the process|227|
|3.30.3|Rating rules with other processes|228|
|**3.31** **PIM.**|**3 Process Improvement**|229|
|3.31.1|General information|229|
|3.31.2|Rating rules within the process|229|
|3.31.3|Rating rules with other processes|230|
|**3.32** **REU**|**.2 Reuse of Products**|231|
|3.32.1|General information|231|
|3.32.2|Rating rules within the process|232|
|3.32.3|Rating rules with other processes|232|
|**4** **Rati**|**ng Guidelines on Process Capability Level 2**|**233**|
|**4.1** **PA**|**2.1 Process Performance Management**|235|
|4.1.1|General information|235|
|4.1.2|Rating rules within the process attribute|236|
|4.1.3|Rating consistency|245|
|**4.2** **PA**|**2.2 Work Product Management**|247|
|4.2.1|General information|247|
|4.2.2|Rating rules within the process attribute|247|
|4.2.3|Rating consistency|252|
|**5** **Rati**|**ng Guidelines on Process Capability Level 3**|**254**|
|**5.1** **PA**|**3.1 Process Definition**|256|
|10 5.1.1|General information|256|






|5.1.|2|Rating rules within the process attribute|256|
|---|---|---|---|
|5.1.|3|Rating consistency within the process attribute|262|
|**5.2**|**PA**|**3.2 Process Deployment**|263|
|5.2.|1|General information|263|
|5.2.|2|Rating rules within the process attribute|263|
|5.2.|3|Rating consistency within the process attribute|266|
|**5.3**|**Rati**|**ng consistency**|267|
|5.3.|1|Rating rules within capability level 3|267|
|5.3.|2|Rating rules between capability level 2 and 3|269|
|**6**|**Und**|**erstanding Capability Level 4**|**271**|
|**7**|**Und**|**erstanding Capability Level 5**|**273**|
|**Part**|**2: G**|**uidelines for Performing the Assessment**|**275**|
|**8**|**Doc**|**umented Assessment Process**|**276**|
|**8.1**|**Intro**|**duction**|276|
|**8.2**|**Ass**|**essment input and output**|277|
|8.2.|1|Assessment plan|277|
|8.2.|2|Assessment inputs|278|
|8.2.|3|Assessment report|279|
|8.2.|4|Objective evidence gathered|279|
|**8.3**|**Part**|**ies and roles involved in the assessment**|280|
|**8.4**|**Ass**|**essment activities**|282|
|8.4.|1|Prepare the assessment|282|
|8.4.|2|Perform the assessment|286|
|8.4.|3|Report the assessment|292|
|**9**|**Imp**|**rovement Process**|**295**|
|**9.1**|**Intro**|**duction**|295|
|**9.2**|**Imp**|**rovement activities**|295|
|9.2.|1|Plan the improvements|295|
|9.2.|2|Perform the improvements|297|
|9.2.|3|Track the improvement to closure|298|







|**10** **Rec**|**ommendations for Performing an Assessment**|**300**|
|---|---|---|
|**10.1** **Ass**|**essment results**|300|
|10.1.1|Confidentiality of information|300|
|10.1.2|Handling the assessment results|300|
|**10.2** **Vali**|**dity of assessments**|301|
|10.2.1|Area of validity of the assessment results|301|
|10.2.2|Period of validity of assessment results|301|
|**10.3** **Perf**|**orming an assessment**|303|
|10.3.1|General information|303|
|10.3.2|Assessment scheduling|303|
|10.3.3|Individuals involved in the assessment|304|
|10.3.4|Composition of the assessment team|304|
|**10.4** **Ass**|**essment Report**|305|
|10.4.1|General information|305|
|10.4.2|Formal information about the assessment|305|
|10.4.3|Purpose and scope of the assessment|306|
|10.4.4|Participants of the assessment|306|
|10.4.5|Constraints|307|
|10.4.6|Assessment results|308|
|**11** **Req**|**uirements relating to Assessor Qualification**|**310**|
|**11.1** **Req**|**uirements for assessors**|310|
|**11.2** **Req**|**uirements for lead assessors**|310|
|**11.3** **Req**|**uirements for non-lead assessors**|311|
|**Bibliogr**|**aphy**|**312**|







# **List of Figures** 

|_Figure 1-1: Recommended VDA Scope and optional processes_29|
|---|
|_Figure 1-2: Recommended VDA Scope and optional processes_30|
|_Figure 2-1: Possible use of process instances to represent  a_ _mechatronic product composition_ 47|
|_Figure 2-2: Possible use of process instances to represent  a_ _microcontroller or system-on-chip_ 48|
|_Figure 2-3: Example architecture_ 50|
|_Figure 2-4: Consistency and traceability between system and_ _software work products_ 56|
|_Figure 2-5: Consistency and traceability between system and_ _hardware work products_ 57|
|_Figure 2-6: Consistency and traceability between ML work products_ 57|
|_Figure 2-7: Affected parties vs. involved parties_ 64|
|_Figure 2-8: “Agree” vs. “Summarize and communicate”_ 66|
|_Figure 2-9: Element, component, and unit_ 66|
|_Figure 2-10:_ _Software unit behavior and unit integration,  component_ _behavior, and software component-level verification_ 68|
|_Figure 2-11: Collaborating entities_ 82|
|_Figure 2-12: Interdependencies of a project  integrating products_ _from other parties_ 83|
|_Figure 3-1: Transformation of stakeholder requirements into system_ _requirements_ 116|
|_Figure 3-2: Traceability and consistency between SW requirements_ _and SW components and SW units via dynamic_ _interaction models_ 149|
|_Figure 3-3: Examples of inconsistent status between problems and_ _other associated work items_ 206|







- _Figure 6-1: Understanding of capability level 4 for one particular process instance_ 272 

- _Figure 7-1: Understanding of capability level 5 on reducing variation across process instances based on common causes_ 274 





# **List of Tables** 

- _Table 2-1: SWE.x concepts since Automotive SPICE_<sup>_®_</sup> _version 4.0_ 

|70|
|---|



- _Table 2-2: Applicable processes for products that are  developed external to the assessed project_ 84 

- _Table 3-1: Non-exhaustive examples_ 118 





# **Terms and Glossary** 

In the following, definitions of terms used in the present volume are provided. When applicable, a citation of the definition provided in the ISO/IEC 330xx process assessment series of standards is given in italic letters. 

Please refer to ISO/IEC 33001:2015 _[ISO33001]_ for a full glossary of the terms used in the ISO/IEC 330xx series. 

|**Term**|**Definition**|
|---|---|
|Assessing organization|The organization which performs the assessment.|
|Assessment log|The formal documentation of the execution of an assessment drawn up by the assessor. The assessment log is the evidence of the assessor’s assessment activities and is provided to the certification body.|
|Assessment scope|_Definition of the boundaries of the assessment, provided as_ _part of the assessment input, encompassing the boundaries of_ _the organizational unit for the assessment, the processes to be_ _included, the quality level for each process to be assessed,_ _and the context within which the processes operate._ _→ [ISO/IEC 33001:2015, 3.2.8]_|
|Assessment sponsor|_Individual or entity, internal or external to the organizational_ _unit being assessed, who requires the assessment to be_ _performed and provides financial or other resources to carry it_ _out._ _→ [ISO/IEC 33001:2015, 3.2.9]_|
|Assessment team|_One or more individuals who jointly perform a process_ _assessment._ _→ [ISO/IEC 33001:2015, 3.2.10]_|
|Assessor|_Individual who participates in the rating of process attributes._ _→ [ISO/IEC 33001:2015, 3.2.11]_|
|Audit|_A systematic, independent and documented process for_ _obtaining audit evidence [records, statements of fact or other_ _information which are relevant and verifiable] and evaluating it_ _objectively to determine the extent to which the audit criteria_ _[set of policies, procedures or requirements] are fulfilled._ _→ [ISO 19011]_|







|**Term**|**Definition**|
|---|---|
|Automotive SPICE<sup>®</sup>|A process assessment and reference model conformant to the requirements of ISO/IEC 33004:2015_[ISO33004]_. It is primarily addressing the development of embedded software-based systems within the automotive domain. It can be downloaded free of charge on_www.automotivespice.com_.|
|AUTOSAR|**AUT**omotive**O**pen**S**ystem**AR**chitecture: an initiative by the automotive industry for standardization of software in electronic control units (www.autosar.org).|
|AUTOSAR domains|Categories used to classify electronic control units by their area of application, e.g., chassis, powertrain, telematics, body.|
|Capability level|Point on a scale of achievement of the process capability derived from the process attribute ratings for an assessed process.|
|Certification body|A central body that administrates the certification information of the trained assessors and classifies these assessors by their qualifications and practical experience according to a certification scheme.|
|Certification scheme|A set of rules and procedures used by a certification body to certify assessors.|
|COTS|Commercial Off The Shelf|
|Evidence|Artifact or information reflecting practice performance. Evidence is used during assessments to understand process performance and can comprise documents, oral information, data or information from tools or other sources.|
|Evidence repository|Repository for storing obtained evidence.|
|Feedback presentation|A process step at the end of the assessment, when the assessment team provides feedback on the results. It usually covers the main strengths and potential improvements. The set of provisional process capability profiles is also presented if appropriate.|
|Findings|The evaluations documented by assessors regarding strengths and potential improvements of the assessed organizational unit, based on verbal affirmations from interviews and work products presented (→_Evidence_).|
|FOSS|Free and Open-Source Software|
|Indicator|_Sources of objective evidence used to support the assessor’s_ _judgment in rating process attributes._|







|**Term**|**Definition**|
|---|---|
||_→ [ISO/IEC 33001:2015, 3.3.1]_|
|Lead Assessor|_Assessor who has demonstrated the competencies to conduct_ _an assessment and to monitor and verify the conformance of a_ _process assessment._ _→ [ISO/IEC 33001:2015, 3.2.12]_|
|NDA|**N**on-**D**isclosure**A**greement|
|OEM|“**O**riginal**E**quipment**M**anufacturer.” In the automotive industry this term is used to describe the vehicle manufacturers. (See also →_Tier 1…n_).|
|Organization assessed|The organizational unit which is assessed. This usually refers to projects in one or more departments in the assessed organization.|
|Practice level|Lowest level of granularity within the Automotive SPICE<sup>®</sup> process assessment model, determined by the “base practices” and “generic practices” of the processes. Strengths and potential improvements should be traceable to this level and are derived from expectations regarding a state-of-the-art implementation of the practices.|
|Process assessment model (PAM)|_Model suitable for the purpose of assessing a specified_ _process quality characteristic, based on one or more process_ _reference models._ _→ [ISO/IEC 33001:2015, 3.3.9]_|
|Process capability|A characterization of the ability of a process to meet current or projected business goals.|
|Process context|_Set of factors, documented in the assessment input, that_ _influence the judgment, comprehension, and_ _comparability of process attribute ratings._ _→ [ISO/IEC 33001:2015, 3.2.16]_|
|Process measurement framework|_Schema for use in characterizing a process quality_ _characteristic of an implemented process._ _→ [ISO/IEC 33001:2015, 3.4.6]_|
|Process (capability) profile|_Set of process attribute ratings for an assessed process._ _→ [ISO/IEC 33001:2015, 3.2.18]_|
|Process quality characteristic|_Measurable aspect of process quality; category of process_ _attributes that are significant to process quality._|







|**Term**|**Definition**|
|---|---|
||_→ [ISO/IEC 33001:2015, 3.4.9]_|
|Process reference model (PRM)|_Model comprising definitions of processes in a domain of_ _application described in terms of process purpose and_ _outcomes, together with an architecture describing the_ _relationships between the processes._ _→ [ISO/IEC 33001:2015, 3.3.16]_|
|SPICE|Name of the starting project, elaborating the draft of ISO/IEC TR 15504. These days the term “SPICE” is used colloquially to refer to ISO/IEC 330xx. In PAM 4.0 the acronym stands for Software-based**S**ystems**P**rocess**I**mprovement and**C**apability d**E**termination.|
|Tier 1…n|The term “Tier 1…n” is used to refer to suppliers at various levels in the supply chain. Direct suppliers to the OEM are referred to as “Tier 1”, a supplier to a Tier 1 supplier is referred to as a “Tier 2”, etc.|
|VDA|“**V**erband**d**er**A**utomobilindustrie”, the German Association of the Automotive Industry|











# **Introduction** 

The intent of this publication is to revise the Blue-Gold Book Automotive SPICE<sup>®</sup> Guidelines version 2 to improve the quality and reproducibility of assessment results. 

The objective is to give necessary clarifications and recommendations for the application of Automotive SPICE<sup>®</sup> for the purpose of performing assessments and monitoring of resulting process improvements in the development of software-based systems. 

To fulfill this mandate, the following activities were performed: 

- Improving the Automotive SPICE<sup>®</sup> Process Assessment and Reference Model regarding structure, inconsistencies, clarifications and additional concepts. This was done with the publication of the 4.1 version of Automotive SPICE<sup>®</sup> PRM/PAM _[AS41]_ . 

- Improvement and update of the guidelines on the interpretation of Automotive SPICE<sup>®</sup> and on Assessment Performance. This is provided by the current publication. 

- Setting requirements for the qualification of assessors and updating the existing procedures, training materials and examinations. This will be done in collaboration with the international assessor certification scheme (intacs<sup>®</sup> ) to accompany the release and roll-out of this publication _[intacs]_ . 

The current publication will replace the existing Blue-Gold Print Automotive SPICE<sup>®</sup> Guidelines version 2 and can be applied with its official publication in the VDA QMC online shop. 

The present publication addresses the mandate by providing two parts: 

### **Part 1: Interpretation and rating guidelines** 

This part provides rules for the rating performed in an assessment. 





### **Part 2: Guidelines for performing the assessment** 

By defining the requirements for the assessment process, it is intended to standardize the procedure, so that the companies involved in an assessment can follow a defined assessments approach. This present volume specifies the requirements related to the assessment process, as well as the qualification of assessors carrying out assessments based on Automotive SPICE. 

All rules for rating in assessments reflect best practices from assessors having extensive experience in assessments based on Automotive SPICE<sup>®</sup> in various applications. 

Besides the knowledge of the participating members and third-party members involved, the present publication leverages other sources giving valuable input, which has been proven in many years of assessment practice and assessor trainings. For particulars see bibliography. 





# **Document scope** 

The scope of the current document is to support assessments using Automotive SPICE<sup>®</sup> . It addresses the process of performing the assessment and in detail the rating performed in an assessment. It is based on the 4.0 version of the Automotive SPICE<sup>®</sup> Process Assessment and Reference Model. 

Automotive SPICE<sup>®</sup> 4.0 is a full process assessment model (incl. reference model) complying to the requirements of ISO/IEC 33004 _[ISO33002]_ . It can be used on its own to perform assessments. The intention of this publication is NOT to replace or extend the Automotive SPICE<sup>®</sup> PAM or PRM. 

The guidance given in Part 1 of this document is intended to support reproducible assessment results but cannot reflect all the variety in practicing engineering, management and supporting processes. Assessment teams need to understand the context of the assessed organization before they judge a rating rule from this document to be applicable. Lists and enumerations that supplement the process related guidance need not be interpreted as checklists for implementation and are not intended to be complete. References to rating rules must not be used as weakness statement to justify a rating of an indicator or a process attribute. 

The guidelines are also applicable for other PAM having the same measurement framework (e.g., Automotive SPICE for Cybersecurity). 

The aim of the Part 2 of this document is to set guidelines for the application of Automotive SPICE<sup>®</sup> to assist the assessors while planning, executing and reporting the assessment. Furthermore, it specifically addresses the improvement process to resolve issues found in an assessment. 

The target audience is predominantly assessors who are active in the automotive domain but can also be seen as an additional input for assessments in other domains. It also addresses other parties or roles involved or affected by an Automotive SPICE<sup>®</sup> assessment such as the assessing organization, the assessed organization or the assessment sponsor. 





In addition, the document is intended to support the understanding of the assessment process and should be taken as a basis for clarification in case of dissent about the result of an assessment. 

# **Relation to ISO/IEC 330xx series** 

The ISO/IEC 330xx series of international standards define the requirements and resources needed for process assessment. Several standards in the ISO/IEC 330xx family were intended to replace and extend parts of the former ISO/IEC 15504 series. 

ISO/IEC 330xx process assessments are conducted based on three core elements: 

- process models that define processes, the entities that are the subject to assessment; 

- process measurement frameworks that provide scales for evaluating specified attributes, and 

- a specification of the process to be followed in conducting assessments. 

The intention of the working group 13 of the VDA QMC was to provide a domain specific set of documents covering these three elements for performing assessments conformant to ISO/IEC 33002 _[ISO33002]_ . This has been achieved 

- by providing the Automotive SPICE<sup>®</sup> process reference and assessment model _[AS41],_ 

- by defining a measurement framework derived from ISO/IEC 33020:2019 _[ISO33020]_ for assessment of process capability using the Automotive SPICE<sup>®</sup> PAM, and 

- by submitting a documented assessment process conformant to ISO/IEC 33002 _[ISO33002]_ in Chapter 6 of this volume. 

# **Relation to Automotive SPICE**<sup>**®**</sup> 

At the beginning of the development of Automotive SPICE<sup>®</sup> 4.0, different extensions to the previous version 3.1 were evaluated by the working group 13 to provide an updated process set suitable for assessments in the automotive domain. Contrary to the version 1.0 of the Guidelines for Automotive SPICE<sup>®</sup> this documentation covers all processes in the process assessment model. 





Since the scope of application has been enlarged to cover different engineering domains, the working group 13 decided to define a new recommended scope for performing assessments. This was done to avoid increasing the effort involved in performing an assessment and provide reproducibility of assessment results. 

It is a principle of process assessments according to the ISO/IEC 330xx series that the process scope (the selection of processes to be examined in an assessment) might be adapted in agreement with the sponsor and with respect to the purpose of the assessment. 





