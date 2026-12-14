# **3 Rating Guidelines on Process Performance (Level 1)** 

# **3.1 ACQ.4 Supplier Monitoring** 

_The purpose is to track and assess the performance of an external contract-based supplier company against agreed commitments._ 

# **3.1.1 General information** 

The customer (which can also be a supplier acting as a customer) must introduce a supplier monitoring process for the following relationships with external contract-based suppliers: 

- supplier develops a product or component based on the customer requirements 

- supplier delivers a product or component with off-the-shelf subcomponents based on customer requirements 

Interfaces between supplier and customer have to be established for exchanging, monitoring, and tracking all relevant information between both parties. Even for component deliveries (e.g., commercial off-the-shelf), interfaces shall be set up and maintained for managing changes and problem reports. 

## **3.1.1.1 Monitoring all contract-based suppliers** 

All project-relevant contract-based suppliers must be tracked and their performance against the agreed requirements assessed. Based on the context of the project, this may include suppliers for engineering services, commercial off-the-shelf products, firmware, etc. Excluded from ACQ.4 are suppliers delivering products without any support (e.g., open-source software). 

## **3.1.1.2 Completeness of agreements with supplier** 

Agreements between supplier and customer have to be established and maintained, which cover: 





- supplier’s content and scope 

- relevant requirements and standards from the customer 

- interface agreement 

- exchanged information between customer and supplier 

- joint activities across the interfaces, such as joint problem and change management, and joint reporting and reviews 

- responsibilities and stakeholders 

- escalation mechanism 

Examples for such agreed documents are DIAs (Distributed Interface Agreements), SOWs (Statements Of Work), license agreements, etc. 

# **3.1.2 Rating rules within the process** 

The following figure shows the relationships between ACQ.4 base practices as well as their relationships to other processes: 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0112-10.png)


<!-- Start of picture text -->
BP3 BP1 Review development work Agree on and maintain products with the supplier joint activities BP4 according to Review progress of the supplier BP2 Exchange all agreed  BP5 information Act to correct deviations <!-- End of picture text -->

## **Rating rules:** 

- **[ACQ.4.RL.1]** If the indicator BP1 is downrated due to incomplete agreements about exchanged information between customer and supplier, the corresponding indicator BP2 shall be downrated. 

# **3.1.3 Rating rules with other processes** 





None. 





# **3.2 SPL.2 Product Release** 

_The purpose is to control the release of a product to the intended customer._ 

# **3.2.1 General information** 

During product development, the functional content that is agreed upon with the customer or a development partner is usually implemented in an iterative and incremental way. The prioritization of the functionalities to be realized is done via the requirements analysis processes SYS.2, SWE.1, HWE.1 and MLE.1. 

# **3.2.2 Rating rules within the process** 

## **3.2.2.1 Release scope** 

The sequence of implementing these functionalities is determined in the release scope. The release scope is not necessarily a separate document. The relevant release planning aspects can be part of the project´s schedule. 

## **Rating rules:** 

**[SPL.2.RL.1]** If the scope of the current release is not identified in detail (features and/or functions per release), the indicator BP1 shall be not rated higher than P. 

A release package consists usually of the released product, the information about the product and the release, and supporting tools as needed. 

## **3.2.2.2 Release note** 

Changes and improvements that are made to the content of the delivered product compared to previous releases shall be documented in the release note. 

## **Rating rules:** 

**[SPL.2.RL.2]** If the release notes do not describe changes compared to previous releases, BP6 shall be downrated. 





# **3.2.3 Rating rules with other processes** 

The information regarding verification and validation results of the product must be taken into account. 

## **Rating rules:** 

**[SPL.2.RL.3]** If the content in the release notes is inconsistent with the results from VAL.1, SYS.4, SYS.5, SWE.4, SWE.5, SWE.6, HWE.3, HWE.4, then SPL.2.PA1.1 shall not be rated higher than P. 





# **3.3 SYS.1 Requirements Elicitation** 

_The purpose is to gather, analyze, and track evolving stakeholder needs and requirements throughout the lifecycle of the product and/or service to establish a set of agreed requirements._ 

# **3.3.1 General information** 

## **3.3.1.1 Direct or indirect traceability to customer requirements** 

Customer requirements specifications (being stakeholder requirements) may include sub-domain requirements or design constraints (e.g., software, hardware) that clearly do not address the system requirements (SYS.2) but instead the software and hardware sub-domains (SWE.1, HWE.1). Also, customer specifications often include design constraints, namely, exact demands on 'how’ something must be done or implemented, thereby addressing the system architecture (SYS.3) or the software and hardware designs (SWE.2, SWE.3, HWE.2) directly. In contrast to design constraints, requirements generally describe the problem space leaving open the solution space. 

Since customer requirements specifications are to be distilled and transformed by the supplier into system requirements SYS.2 (see Figure 3-1), such sub-domain customer requirements and design constraints must not “just” be taken as is without further evaluation. The original intention and problem behind such sub-domain customer requirements and customer design constraints are to be identified. This may lead to new and necessary (but formerly unidentified) system-level requirements that may or may not replace those customer sub-domain requirements and design constraints. This is exactly what is behind the purpose of SYS.1: eliciting the actual wants, needs, and intentions behind seemingly fixed stakeholder requirements, discussing them, and finally agreeing on the results. This helps to make sure that no “hidden” system requirement is neglected. 






![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0117-00.png)


_Figure 3-1: Transformation of stakeholder requirements into system requirements_ 

In some cases, if after a sound evaluation clarity is reached on why 

- the customer needs to insist on the sub-domain requirement or on design constraint – even if more economically or technologically more suitable design solutions might be possible – (note that the supplier is in charge of the overall solution space and the customer may not have a full overview of the impact of such design constraints on the supplier’s overall solution), or 

- the sub-domain requirement or design constraint, respectively, has no unidentified impact or side-effect on existing system requirements and system architectural decisions, 

then the customer design constraint or customer sub-domain requirement may still actually be confirmed as such. In such cases, 





the respective sub-domain requirement or design constraint does not need to be repeated at (i.e. copied to) different levels of requirements specifications or designs, respectively. Instead, it may be directly put into the corresponding sub-domain requirement specification (SWE.1/HWE.1) or reflected at the respective design level (SYS.3, SWE.2, SWE.3, HWE.2), with direct traceability to the customer specification only. However, this must be agreed to by the sub-domain and system representatives. Such agreements further represent and promote early interaction of different domain experts, thereby contributing to reducing requirements interpretation issues early. 

## **3.3.1.2 Vertical tracing to stakeholder requirements** 

There may be customer requirements (being stakeholder requirements) that address or represent properties or characteristics of the direct physical end product. Other customer requirements may address work product or process characteristics like MISRA guidelines, coding guidelines, reaching Automotive SPICE<sup>®</sup> capability level x (see Table 3-1 for examples). 

Only the former, but not the latter, are subject to 

- vertical downward traceability. Their identification can be documented via, e.g., requirements structuring or tool-based attributes (see Table 3-1 for examples), and 

- horizontal traceability to verification measures (as defined in the Automotive SPICE<sup>®</sup> PAM glossary) in SYS.4, SYS.5, SWE.4, SWE.5, SWE.6, HWE.3, and HWE.4. 

In contrast, stakeholder requirements that address work product or process characteristics are still to be verified or validated, respectively (as any requirement must be). This can be done, for instance, by 

- either commenting in, e.g., the customer specification that, e.g., process requirements are already satisfied by a supplier standard process or work instruction. In this case, they do not need to be added to the SYS.2 requirements, 





- or if not already covered as stated above, by still adding them to the SYS.2 requirements to not lose their verification. 

Note, however, that such verification is not subject to horizontal traceability to SYS.4, SYS.5, SWE.4, SWE.5, SWE.6. HWE.3, and HWE.4 because the evidence will not be verification measures according to the definition in the Automotive SPICE<sup>®</sup> PAM glossary (see Table 3-1 for examples). Further note that Automotive SPICE<sup>®</sup> is not a lifecycle model (see Automotive SPICE<sup>®</sup> PAM subchapter 3.3.4). This means that, for example a system testing department Is not automatically responsible for verifying, for example, process requirements. 

_Table 3-1: Non-exhaustive examples_ 

**Vertical tracing?** Requirements for work products/artifacts, e.g.: Not traced, but to be evidenced by, • MISRA rules e.g., corresponding verification • coding guidelines results • code metrics Process requirements, e.g.: • Level 2 process capability according to Not traced, but to be evidenced by, Automotive SPICE<sup>®</sup> e.g., assessment and audit reports • compliance with process standards Direct functional end product characteristics, e.g.: To be traced and evidenced by, • CAN matrix e.g., verification/validation results • behavior Direct non-functional end product characteristics, e.g.: To be traced and evidenced by, • weight  weight e.g., verification/validation results 

- weight  weight 

- response times 





Production requirements, e.g.: 

- soldering process 

Not traced, but to be evidenced by verification results 

- capability of inspection equipment 

# **3.3.2 Rating rules within the process** 

Rules for rating consistency between the BPs in this process are not defined. This is due to the nature of BPs as describing separate concerns that will be addressed individually. Furthermore, a process attribute shall be rated based on the process performance indicators, namely, not based on a subset. 

# **3.3.3 Rating rules with other processes at level 1** 

None. 





# **3.4 SYS.2 System Requirements Analysis** 

_The purpose is to establish a structured and analyzed set of system requirements consistent with the stakeholder requirements._ 

# **3.4.1 General information** 

Stakeholder requirements can contradict one another, such as legal regulations versus specific customer needs. Such cases need to be clarified with the customer. 

## **3.4.1.1 Iterative vs. incremental development** 

Normally, the functional content in the product changes iteratively and incrementally: it evolves across releases. The term “increment” can be understood as adding a feature or element that did not exist before (analogy: building a house). The term “iteration” can be understood as refining, or adapting, an existing feature or element (analogy: a sculptor working on a sculpture). 

Therefore, the complete set of requirements of the final product does not necessarily have to be available at the project start. Rather, release scopes agreed with the customer will define increments and iterative rework. In this respect, requirements creation can be driven by release definitions over time. 

## **3.4.1.2 Analysis of impact on the system context** 

SYS.2.BP1 specifies the requirements for the system under consideration alone, namely, the ones the system shall implement. In contrast, BP4 asks for the impact and consequences the system has on its system context because of those requirements. In requirements engineering the term “system context” is a defined technical term. Its meaning denotes anything outside or beyond the boundary of the system under consideration in SYS.2. Elements in the system context like 

- human users, 

- other mechatronic systems, or 

- other controller devices 





trigger the system’s functionalities, are receivers and users of results of the system’s functionalities, interact with the system, or have interfaces with the system. Note that “interface” here may not only refer to direct interaction interfaces but also indirect ones. For example, another system installed in very close proximity of the system under consideration may suffer from its heat or radiation emission. 

In alignment with subchapter 2.3.2, examples are: 

- vehicle – noise, exhaust, leakage (e.g., fuel, oil, water, gas, refrigerants) 

- end user interfaces – stress, distraction, discomfort or fatigue because of poorly designed or over-designed HMIs 

- mechatronic system – vibration, acoustics, forces (e.g., tailgate, automatic door access system), leakage (oil, refrigerant…), stored energy (e.g., pre-loaded springs), moving or rotating elements, kinetic energy, electrostatic and electromagnetic phenomena, electrically live parts, debris of worn parts, etc. 

- • ECU – signal quality, emission of heat or radiation, size conflicting with the designed mounting space, weight conflicting with connection technology used in the system context 

Such impact on the system context needs to be communicated back to the owners of the respective elements in the system context. This impact may or may not lead to changes of the requirements of the system under consideration of the system context. 

Note that for SWE.1 and HWE.1 the decision was to keep the term operating environment for two reasons: 

1. The usage of the term “system” might not appear intuitive for processes that deal with software and hardware only. 

2. Software runs on a target which is better expressed by using “operating environment.” 





## **3.4.1.3 Structuring of requirements and mapping to releases** 

A possible approach to prioritizing requirements is the allocation of requirements to releases. The use of such an approach will imply that the content of the next and future releases is defined. 

Further ways of structuring requirements are, for example, using attributes in tools for categorization, a hierarchical headline structure with an adequate depth. 

## **Rating rules:** 

**[SYS.2.RL.1]** If there is no evidence for prioritization but a separate release plan consistently mapping system functionality to future releases, then SYS.2.BP2 shall not be downrated. 

## **3.4.1.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.4.2 Rating rules within the process** 

**3.4.2.1 System requirements** 

## **Rating rules:** 

**[SYS.2.RL.2]** If different approaches of documenting requirements are used concurrently (e.g., word processor file, Application Lifecycle Management tool, database), then SYS.2.BP1 shall not be downrated. 

**[SYS.2.RL.3]** If not all system requirements are derived from, and traced to, the customer requirements but to internal standard requirements or to a product line/platform according to a reuse or application strategy, then SYS.2.BP1 and SYS.2.BP5 shall not be downrated. 

**[SYS.2.RL.4]** If not all system requirements of the final product are available because of release-driven incremental development, then SYS.2.BP1 and SYS.2.BP2 shall not be downrated. 





## **3.4.2.2 Structuring of requirements** 

To support the understanding in subchapter 2.3.3.3: 

## **Rating rules:** 

**[SYS.2.RL.5]** If the notions “functional” and “non-functional” are the only requirements structuring, categorization, or classification criterion, then SYS.2.BP2 shall be rated as N. 

**[SYS.2.RL.6]** If the notions “functional” and “non-functional” are not used as a structuring, categorization, or classification criterion, then SYS.2.BP2 shall not be downrated. 

## **3.4.2.3 Analysis of requirements** 

The indicator SYS.2.BP3 says “ _Analyze system requirements. …and to support project management regarding project estimates.”_ This means, for example: 

- Consider an analysis that was done on a set of 100 requirements together with the project manager during a project progress meeting. As a result, 40 out of the 100 requirements were decided to be rejected, therefore being attributed as such with an accompanying comment providing expectations. 

- Consider a set of 10 requirements that are planned for the next release. The development team reports to the project manager that this is no longer feasible due to resource constraints. The decision is to not change the status of those 10 requirements but to reallocate them to future releases in agreement with the relevant stakeholders. This can be shown by comparing the release plans (which is the process context of MAN.3 but not SYS.2). 

Analysis of requirements can be done by means of using, for instance, tool-based attributes, or comments added to the requirements text. 

The analysis of system requirements is the basis for a correct implementation. Even though requirements sometimes appear very simple, a well-founded analysis shall be conducted for those 





requirements. The scope and appropriateness of the analysis depends on the context of product (e.g., platform). The results of analysis can vary from a simple attribute to a complex simulation or the building of a demonstrator to evaluate the feasibility of system requirements. 

Analysis of requirements may – but does not have to – be done as a part of a review. 

The reason for having associated this BP with the supporting of project management regarding project estimates is the following: revising system requirements by means of an analysis may (re)define the scope of work. Once this solution is settled, SYS.5 will select verification measures for addressing exactly that problem space. In other words, SYS.5 itself does not change that problem space, therefore does not alter the overall project’s scope of work. 

## **Rating rules:** 

**[SYS.2.RL.7]** If analysis results of requirements are not demonstrated by means of separate analysis reports or review records but by means of, e.g., tool-supported attributes or toolsupported commenting, then SYS.2.BP3 shall not be downrated. 

**[SYS.2.RL.8]** If analysis of system requirements regarding technical feasibility is covered by effective risk management, then SYS.2.BP3 shall not be downrated. 

**[SYS.2.RL.9]** If analysis results of system requirements regarding impact on estimates is not consistently used by project management (MAN.3), then SYS.2.BP3 shall not be downrated. 

## **3.4.2.4 Traceability and consistency** 

System requirements are derived from stakeholder requirements. During the process of analysis of system requirements, inconsistencies between stakeholder requirements and system requirements may occur as the customer does not always update his requirements. 

## **Rating rules:** 





**[SYS.2.RL.10]** If a system requirement is no longer consistent with stakeholder requirements because of a meaningful adaptation, but the stakeholder does not adapt his respective requirement correspondingly and evidence of the agreement is available, then SYS.2.BP5 shall not be downrated. 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.4.3 Rating rules with other processes at level 1** 

None. 





**3.5 SYS.3 System Architectural Design** 

_The purpose is to establish an analyzed system architecture consistent with the system requirements._ 

# **3.5.1 General information** 

The architecture is mainly non-functional requirements-driven, and system architectural design decisions may lead to iterative system requirements rework. This can be the case if, for example, it is found that two non-functional requirements cannot technically be met at the same time. 

Example: 

A signal shall be processed by the system with a cycle time of 10 msec, while throughput is limited to 1000 bus messages per minute (resulting best-case in 60 msec per bus message). 

## **3.5.1.1 Specifying a system architecture** 

The system architectural design is the highest level of a design description of the system encompassing a collection of views dealing with different aspects (e.g., static structure, functional decomposition dynamics etc.). These views are architecture visualizations required for communication, discussion, reviews, analysis, evaluation, planning, change request analysis, impact analysis, maintenance, etc. of the system. 

There is no common definition of which views are required and no criteria for the completeness of such views. However, essential views are 

1. (at least one) static view providing an overview of the structure; and 

2. (at least one) dynamic view describing the designated behavior behind system functionalities. 

In most cases the system architectural design is a graphical representation of the system supplemented by textual explanations. 





Static system architecture views allow the recursive decomposition of the system into manageable elements with high cohesion and low coupling. This decomposition supports the assignment of requirements to the architectural elements and will help the organization to distribute the work. An architectural design may need to include elements that are developed externally, such as platform, third-party parts, COTS, etc. 

At the stage of system architectural design, the allocation may reasonably be done at the level of suitable requirement clusters (e.g., a chapter representing a system service or use case in a requirements specification) but not necessarily at the level of a single requirement. 

## **3.5.1.2 Analysis of the system architecture (BP3) vs. SYS.4** 

Note for SYS.3.BP3, it explains that techniques for analyzing the system architectural design can be, for instance, prototyping, simulations, or qualitative analyses (e.g., FMEA approaches). This might raise the questions whether SYS.3.BP3 and SYS.4 are somewhat redundant, and if the process purposes SYS.3 and SYS.4 are overlapping. However, this is not the case, because: 

- SYS.4 verifies if a given physical sample reveals the characteristics defined by the system design. This means, the “object-under-verification” is the physical sample. 

- In contrast SYS.3.BP3 determines whether the system architectural design itself, i.e. whether the documented information is appropriate. This means the “object-underanalysis” is not a physical sample but the documentation representing the design decisions. 

# **3.5.2 Rating rules within the process** 

## **3.5.2.1 Analyzing the system architecture** 

The following BP has been introduced in SYS.3 (and similarly in SWE.2): 

_SYS.3.BP3: Analyze system architecture. Analyze the system architecture regarding relevant technical design aspects related to the product lifecycle,_ 





_and to support project management regarding project estimates, and derive Special Characteristics for hardware elements. Document a rationale for the system architectural design decision._ 

This is to be able to reflect, for example: 

- cybersecurity, such as vulnerability analyses 

- functional Safety, such as safety analyses and dependent failure analyses according to ISO 26262 _[ISO26262]_ 

- robustness needs 

The reason for having associated this BP with the supporting of project management regarding project estimates is the following: Revising system architectural solutions because of an architectural analysis may (re-)define the scope of work. Once this solution is settled, SYS.4 will select verification measures for addressing exactly that solution space. This is to say, SYS.4 itself does not change that solution space and therefore does not alter the overall project’s scope of work. 

## **Rating rules:** 

**[SYS.3.RL.1]** If non-quantitative analysis approaches or techniques are used and adequate but no quantitative ones, then SYS.3.BP3 shall not be downrated. 

## **3.5.2.2 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.5.3 Rating rules with other processes at level 1** 

None. 





# **3.6 SYS.4 System Integration and Integration Verification** 

_The purpose is to integrate systems elements and verify that the integrated system elements are consistent with the system architecture._ 

# **3.6.1 General information** 

- **3.6.1.1 Why there is no “production data compliant sample” BP in SYS.4/SYS.5** 

The processes HWE.3 and HWE.4 include such a BP because hardware production data compliance does not automatically imply design compliance. In contrast, SYS.4 and SYS.5 do not have such a BP, as there is no corresponding notion of ‘system production data’. Furthermore, the process purposes of SYS.4 and SYS.5 are about verifying that a sample is compliant with the design and requirements, respectively. Therefore, a “production data compliance sample” BP in SYS.4/SYS.5 would be redundant with these process purposes. 

## **3.6.1.2 Specify verification measures for system integration** 

SYS.4.BP1 requires the identification of the necessary verification infrastructure and environment setup. This may be supported using simulation of the environment such as hardware-in-the-loop simulation, vehicle network simulation, digital mock-up. 

Verification results can support the update of simulation models. 

## **3.6.1.3 Selecting verification measures** 

Evidencing the selection of verification measures could be achieved by, for instance, 

- a document depicting the release content, including a list of verification measures to be done for it, or 

- a meeting with the verification personnel and, e.g, a person responsible for the system design. 





- **3.6.1.4 Analysis of the system architectural design (BP3) vs. SYS.4** 

See subchapter 3.20.1.3. 

# **3.6.2 Rating rules within the process** 

**3.6.2.1 Verification measure definition** 

## **Rating rules:** 

**[SYS.4.RL.1]** If entry/exit criteria are reasonably specified for a set of verification measures instead of each individual verification measure, then SYS.4.BP1 shall not be downrated. 

## **3.6.2.2 Automation of verification measures** 

## **Rating rules:** 

**[SYS.4.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the verification measure definition, then SYS.4.BP1 shall be downrated. 

**3.6.2.3 Exploratory testing vs. traceability/consistency** 

The testing state of the art does not only comprise testing derived from requirements, but also exploratory testing based on experience, such as “error guessing based on knowledge”. This is valuable as it adds to the quality of the product. Therefore, exploratory tests that are based on experience cannot, by definition, be traced to the system requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[SYS.4.RL.3]** If verification measures represent exploratory tests, which, by definition, cannot be traced to the system architectural design, then SYS.4.BP4 shall not be downrated. 





## **3.6.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

**3.6.3 Rating rules with other processes at level 1** 

**3.6.3.1 Verification measures selection vs. release plans** 

**Rating rules:** 

**[SYS.4.RL.4]** If selection of verification measures is properly done but based on an inadequate or incomplete release plan, then SYS.4.BP2 shall not be downrated. 





# **3.7 SYS.5 System Verification** 

_The purpose is to ensure that the system is verified as consistent with the system requirements._ 

# **3.7.1 General information** 

- **3.7.1.1 Why no “production data compliant sample” BP in SYS.4/ SYS.5** 

See subchapter 3.6.1. 

## **3.7.1.2 Specify system verification measures** 

SYS.5.BP1 requires the identification of the necessary verification infrastructure and environment setup. This may be supported using simulation of the environment, such as hardware-in-the-loop simulation, vehicle network simulation, and digital mock-up. 

Verification results can support the update of simulation models. 

# **3.7.2 Rating rules within the process** 

## **3.7.2.1 Verification measure definition** 

## **Rating rules:** 

**[SYS.5.RL.1]** If entry/exit criteria are reasonably specified for a set of verification measures instead of each individual verification measure, then SYS.5.BP1 shall not be downrated. 

## **3.7.2.2 Automation of verification measures** 

## **Rating rules:** 

**[SYS.5.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the verification measure definition, then SYS.5.BP1 shall be downrated. 





## **3.7.2.3 Exploratory testing vs. traceability/consistency** 

The testing state of the art not only comprises testing derived from requirements but also exploratory testing based on experience, such as “error guessing based on knowledge.” This is valuable as it adds to the quality of the product. Therefore, exploratory tests that are based on experience cannot, by definition, be traced or consistent with the software requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[SYS.5.RL.3]** If for those verification measures which represent exploratory tests, no traceability to the system requirements is available, then SYS.5.BP4 shall not be downrated. 

## **3.7.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.7.3 Rating rules with other processes at level 1** 

**3.7.3.1 Verification measures selection vs. release plans** 

## **Rating rules:** 

**[SYS.5.RL.4]** If selection of verification measures is properly done but based on an inadequate or incomplete release plan, then SYS.5.BP2 shall not be downrated. 





# **3.8 SWE.1 Software Requirements Analysis** 

_The purpose is to establish a structured and analyzed set of software requirements consistent with the system requirements and the system architecture._ 

# **3.8.1 General information** 

## **3.8.1.1 Iterative vs. incremental development** 

Normally the functional content in the product changes iteratively and evolves incrementally across releases. The term “increment” can be understood as adding a feature or element that did not exist before (analogy: building a house). The term “iteration” can be understood as refining, or adapting, an existing feature or element (analogy: a sculptor working on a sculpture). 

Therefore, the complete set of requirements of the end product does not necessarily have to be available at the project start. Instead, release scopes agreed with the customer will define increments and iterative rework. In this respect, requirements creation can be driven by release definitions over time. 

## **3.8.1.2 Impact on the operating environment** 

SWE.1.BP1 specifies the requirements for the software under consideration alone, namely the ones the software shall implement. In contrast, BP4 asks for the impact and consequences the software has on its operating environment because of those requirements. Its meaning denotes anything outside or beyond the boundary of the software under consideration in SWE.1. elements in the operating environment like 

- human users, e.g., in case of infotainment systems, 

- the target on which the software is running, or 

- stress, distraction, discomfort or fatigue resulting from poorly designed or over-designed HMIs. 

Such impact on the operating environment needs to be communicated back to be able to make changes. Otherwise, this 





impact may be used to iterate the requirements of the software under consideration. 

# **3.8.2 Rating rules within the process** 

**3.8.2.1 Software development without system requirements** 

In case of software development only, the software requirements may refer directly to the stakeholder requirements. Consequently, consistency and bidirectional traceability must be ensured between stakeholder requirements and software requirements. 

## **Rating rules:** 

**[SWE.1.RL.1]** In the case of software development only, if the traceability and consistency from software requirements to stakeholder requirements are established then SWE.1.BP5 shall not be downrated. 

**[SWE.1.RL.2]** If some software requirements are not derived from system requirements but from platform or product line requirements and are not in contradiction to other requirements, then SWE.1.BP1 shall not be downrated. 

**[SWE.1.RL.3]** If software requirements are not derived from system requirements but from stakeholder requirements which do not affect system requirements or the system architecture and this is agreed with software and system representatives, then SWE.1.BP1 shall not be downrated. 

## **3.8.2.2 Structuring of requirements** 

Software requirements can be grouped or categorized to support an overview and prioritization. See also subchapter 2.3.3.2 here. 

## **Rating rules:** 

**[SWE.1.RL.4]** If “functional” and “non-functional” are the only requirements categorization or classification criterion, then SWE.1.BP2 shall be rated as N. 





## **3.8.2.3 Requirements mapping to releases** 

A possible approach to prioritizing requirements is the allocation of requirements to releases. The usage of such an approach will imply that the content of the next and future releases is defined. 

## **Rating rules:** 

**[SWE.1.RL.5]** If there is no direct evidence of prioritization of the software requirements but a separate release plan is consistently mapping these software requirements to the future releases, then SWE.1.BP2 shall not be downrated. 

**[SWE.1.RL.6]** If the software requirements that are mapped to a particular release do not match with the system requirements mapped to the same release, then SWE.1.BP2 shall be downrated. 

## **3.8.2.4 Analysis of requirements** 

See also subchapter 3.3.1 of SYS.1. 

The indicator SWE.1.BP3 requires 

“ _Analyzing software requirements. …and to support project management regarding project estimates.”_ 

This means, for example: 

- A set of 100 requirements exists. An analysis was done together with the project manager during a project progress meeting. As a result, 40 out of the 100 requirements were decided not to be considered, therefore being attributed as “rejected” with an accompanying comment providing expectations. 

- A set of 10 requirements were planned for the next release. The development team reports to the project manager that this is no longer feasible due to resource constraints. The decision is to not change the status of those 10 requirements but to reallocate them to future releases. This can be shown by comparing the 





release plans (which is the process context of MAN.3 but not SWE.1). 

Analysis of requirements can be done by means of using, for example, tool-based attributes or comments added to the requirements text. 

The analysis of software requirements is the basis for a correct implementation. Even though requirements sometimes appear very simple, a well-founded analysis must be conducted for those requirements. The scope and appropriateness of the analysis depends on the context of product (e.g., platform). The result of analysis can vary from a simple attribute to a complex simulation or the building of a demonstrator to evaluate the feasibility of software requirements. 

The reason for having associated this BP with the supporting of project management regarding project estimates is the following: Revising software requirements by means of an analysis may (re)define the scope of work. Once this solution is settled, SWE.6 will select verification measures for addressing exactly that problem space. This is to say, SWE.6 itself does not change that problem space, therefore does not alter the overall project’s scope of work. 

**Rating rules:** 

**[SWE.1.RL.7]** If analysis results of requirements are not demonstrated by means of separate analysis reports or review records but by means of, e.g., tool-supported attributes or toolsupported commenting, then SWE.1.BP3 shall not be downrated. 

**[SWE.1.RL.8]** If the analysis of software requirements about technical feasibility is covered by risk management, then SWE.1.BP3 shall not be downrated. 

**[SWE.1.RL.9]** If analysis results of software requirements regarding impact on estimates is not consistently used by project management, then SWE.1.BP3 shall not be downrated. 

## **3.8.2.5 No redundant traceability paths** 

SWE.1.BP5 offers the possibility of having two paths for traceability: 136 




- a) between software requirements and the system architecture (SYS.3) 

- b) between software requirements and system requirements (SYS.2) 

However, redundancy (i.e., using the two traceability paths for the very same software requirement at the same time) is neither intended by this BP nor meaningful. Furthermore, it is not intended to express that all or most of the software requirements should be traced to system requirements directly as a default. Which path appears more appropriate must depend on the actual content of the software requirement itself. 

Example 1: system requirements ↔ system architecture ↔ software requirements 

Consider the system requirements demanding a particular and coherent system service. As an architectural solution, different parts of software run on different microcontrollers or (maybe including dual core microcontrollers) on different PCBs, for example. Traceability between software requirements and system architecture would be needed here 

- to allocate different software behavior to the different microcontrollers, 

- as there are different communication mechanisms in between the different pieces of software. 

Example 2: system requirements ↔ software requirements 

The system interface requirements define a particular CAN matrix to be used. Such requirements can be traced to corresponding software requirements directly. 

## **Rating rules:** 

**[SWE.1.RL.10]** If traceability is established for one path only but not for the other redundant path, SWE.1.BP5 shall not be downrated. 





## **3.8.2.6 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 





# **3.8.3 Rating rules with other processes at level 1** 

None. 





# **3.9 SWE.2 Software Architectural Design** 

_The purpose is to establish an analyzed software architecture, comprising static and dynamic aspects, consistent with the software requirements._ 

# **3.9.1 General information** 

## **3.9.1.1 The aim of software architectural design** 

Automotive SPICE<sup>®</sup> emphasizes that requirements are to be systematically broken down into lower levels via design decisions at the respective levels. The idea behind that is: 

- a) not to get overwhelmed with too much information thereby making mistakes ("divide and conquer" principle) 

- b) providing software documentation for future staff so that they do not have to inefficiently learn how the software works from the potentially massive source code 

- c) making sure implicit knowledge is not lost in the documentation and in the final product 

- d) to ensure requirements at the respective level are completely covered 

- e) finally, there is no superfluous software element (i.e., the SW does not contain more than the requirements need) 

Also recall here the general legal obligation to produce supporting documents, product liability risks, etc. 

In this respect, the software architectural design supports the abovementioned expectations by describing the realization solution for the software requirements. 

## **3.9.1.2 Software architectural design** 

Beyond a static and a dynamic view, there is no common definition on which views are required and no criteria for the completeness of the sum of views. The number and kind of views highly depends on the size and complexity of the product. There are some approaches in the industry that specify the kind of information that is required for 





the view (“viewpoints” which are collections of patterns, templates, and conventions for constructing one type of view) and the integration of the views in a complete architectural design description. 

In most cases the software architectural design is a graphical representation of the software supplemented by textual explanations. 

Static software architecture views allow the decomposition of the software into manageable elements with high cohesion and low coupling. This decomposition supports the assignment of requirements to these architectural elements and will help to organize the distribution of the work packages to the developers. Software architectural elements developed outside of the assessment scope (e.g., open-source software, platform software, third-party software, etc.) are also to be included as dedicated elements in the software architectural design and have to be considered as well for interface analysis, dynamic behavior, resource consumption objectives, etc. 

As appropriate the architectural elements are detailed further in the architectural design down to the components as the lowest level elements. The components consist of one or more units and are subject of the software detailed design process (SWE.3) (see “Annex C Terminology” of the PAM for definition of the terms element and component). 

## **3.9.1.3 Regarding interrupts** 

Although, according to the state of the art, interrupt service routines shall not contain any domain logic behavior or complex algorithms, interrupt handling still represents parallel control or even data flows. Especially high interrupt loads may cause interferences in the application. 

Therefore, Automotive SPICE<sup>®</sup> v4.0 considers it important to treat relevant interrupt handling as software units to reflect them in the software design, and the dynamic design in particular. 





# **3.9.2 Rating rules within the process** 

Rules for rating consistency between the BPs in this process are not defined. This is due to the nature of BPs as describing separate concerns that will be addressed individually. Furthermore, a process attribute shall be rated based on the process performance indicators, namely, not based on a subset. 

## **3.9.2.1 Analyzing the software architecture** 

The following BP has been introduced in SWE.2 (and similarly in SYS.3) 

_SWE.2.BP3: Analyze the software architecture. Analyze the software architecture regarding relevant technical design aspects, and to support the project management regarding project estimates. Document the rationales for the software architectural design decisions._ 

This is to be able to reflect, for example: 

- cybersecurity, such as vulnerability analyses 

- functional Safety, such as Safety Analyses and Dependent Failure Analyses according to ISO 26262 _[ISO26262]_ 

- robustness needs 

The reason for having associated this BP with the supporting of project management regarding project estimates is the following: Revising software architectural solutions because of an architectural analysis may (re-)define the scope of work. Once this solution is settled, SWE.5 will select verification measures for addressing exactly that solution space. In other words, SWE.5 itself does not change that solution space and hence does not alter the overall project’s scope of work. 

## **Rating rules:** 

**[SWE.2.RL.1]** If non-quantitative analysis approaches or techniques are used and adequate but no quantitative ones, then SWE.2.BP3 shall not be downrated. 

## **3.9.2.2 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here 





# **3.9.3 Rating rules with other processes at level 1** 

None. 





# **3.10 SWE.3 Software Detailed Design and Unit Construction** 

_The purpose is to establish a software detailed design, comprising static and dynamic aspects, consistent with the software architecture, and to construct software units consistent with the software detailed design._ 

# **3.10.1 General information** 

## **3.10.1.1 The aim of a software detailed design** 

First, see subchapter 3.9.1.1 “The aim of software architectural design” for SWE.2. 

The detailed design is a step in between the software architecture and the implementation in the source code. It makes the software even more comprehensible, thus further contributing to knowledge documentation. Furthermore, it helps to break down the software architectural solution into smaller pieces that are easier to understand, implement and verify ("divide and conquer" principle). Without a detailed design the step from requirements to the code level would still be too big, involving the risk of losing software understanding for others, and impacting maintainability. The detailed design specifies what each software unit shall do and how it interacts with other units, abstracting from programming-language specifics while still guiding the implementation. 

The detailed design is not a mere graphical representation of the source code logic. The representation of a unit in the detailed design can use any means that are effective for understanding, such as UML diagrams, mathematical formulas, textual descriptions. 

## **3.10.1.2 Detailing out software components** 

The software detailed design refines the components specified in the Software Architectural Design process into software units and their interfaces. These software units that are not further refined on the design level and their interfaces are the basis for generating or developing the source code for the derived software units. 





The detailed design for a component describes the approach to satisfy the mapped software requirements by describing how software units will be organized both statically and dynamically. This includes describing how different software units will interact. 

Since Automotive SPICE<sup>®</sup> 4.0 the SWE.3 BPs 1 and 2 explicitly focus on the software units’ own intended technical or domain knowledge-oriented behavior: 

- BP1: Specify the static aspects of the detailed design. For each software component specify the behavior of its software units, their static structure and relationships, their interfaces including… 

- BP2: Specify the dynamic aspects of the detailed design. Specify and document the dynamic aspects of the detailed design with respect to the software architecture, including the interactions… 

## **3.10.1.3 Views on software detailed design** 

Detailed design comprises at least a static and a dynamic view. There is no common definition which views are required nor criteria for the completeness of the sum of views. There are approaches in the industry that specify the kind of information that is required for the other (“viewpoints” which are collections of patterns, templates, and conventions for constructing a type of view) and the integration of the views in a complete detailed design description. 

In most cases, the software detailed design mixes graphical representation with comprehensive textual explanations. 

## **3.10.1.4 What a “software unit” is** 

In the first place, “software unit” is not an implementation-level term but a logical modeling-level term (see SWE.3.BP1). The logical modeling level represents the detailed software design, and a detailed software design is always a semantical abstraction from the source code but not identical with the source code itself. Also, the software architectural design and detailed design are created using the application domain language and entities. Consequently, the view of a software unit being an “inseparable coherent piece of 





behavior” that is also “verifiable standalone” makes it an application domain knowledge perspective in the first place. This is independent of 

- how many C functions will realize the software unit, and 

- • of the *.h and *.c files the software units finally “physically” represented. 

Examples: 

- a. A motor driver *.c file with several C (sub-)functions transforming logical motor commands into IO signals (for the direction of rotation and for PWM / duty cycles for setting the motor speed) can be considered a software unit. A “motor driver” is an application domain entity name with exactly that coherent expected behavior. 

- b. A single C function implements a UML state machine (that is defined for a software Unit in the design model) by means of several switch-case statements (see Example 2 in subchapter 3.11.1.1 “The purpose of code coverage”). This single C function can be considered a software unit, given that it still includes the considered application domain behavior. 

In both examples, at the code level these software units may of course be further divided up into many smaller C functions or even *.c files. In example (b.) specifically all behavior in a case-block might be factored into their own C subfunctions, which makes sense. However, doing so does not change the fact that – from the application domain knowledge perspective – the software unit is still the sum of all those subfunctions. 

A software unit shall be verified against its specification provided in the detailed design (and not against the source code itself). Therefore, carrying such decomposition too far, however, may even introduce code review inefficiency when having to switch between many code files. 

As a result, it can be concluded that a software unit can be either a single subroutine or several subroutines (e.g., a single C function but 





also an entire *.c file containing several C functions) and that the decision of a software unit boundary must also be application domain-driven. 

## **3.10.1.5 Code metrics vs. software unit boundaries** 

A further consequence of the fact that source code only represents an implementation solution for a software unit specification in the detailed design, code complexity metrics are not a driver for determining a software unit boundary. 

## **3.10.1.6 Traceability and consistency** 

First, see also subchapter 3.3.1 of SYS.1 and 2.3.4 on traceability for clusters of information. Generally, it is necessary to understand which software requirement is, finally, represented in the detailed design. Reasons are, for example, 

- comprehension of the logic of the software, 

- efficient impact analysis in the context of changes, 

- proof that there is no dead code, and 

- all software requirements are covered. 

For that purpose, during software requirements analysis the two following traceability options can be considered, depending on the actual content of the requirement: 

## **Option A:** 

Traceability via software architecture. 

Realizing a requirement that requires dynamic behavior and interactions between software components and, consequently, their software units. 

Example: 

Consider the software requirement: 

_“The SW shall write to the MOTOR-POWERING-IO the command START in 60[ms] with a tolerance of +/- 2[ms] when it has detected a_ 





_bus frame content in RECEIVING-IO and the SW is in state OPERATIONAL”_ 

This requirement represents a coherent software service; however, many SW components and units will be involved. Traceability via the _static_ design model (i.e., references between that requirement and each of the individual components/units) may result in an overwhelming number of links; furthermore, such a set of links to individual static elements is rather inconclusive with respect to judging requirement coverage and consistency. In contrast, looking at a sequence through the components/units allows judging whether the requirement really is completely and consistently satisfied (see Figure 3-2). 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0150-02.png)


_Figure 3-2: Traceability and consistency between SW requirements and SW components and SW units via dynamic interaction models_ 

The advantage of this approach is even maximized if 





- atomic individual requirements are grouped to represent coherent end-2-end system/software services, as in use cases, 

- • and then modeling a sequence of software-/system-internal behavioral flow behind the uses cases. This further minimizes the number of traceability links or references while maintaining consistency. 

## **Option B:** 

Traceability between a particular software requirement and a software detailed design element. 

Example: CAN matrix or basis software aspects, such as a list of diagnosis identifiers inherent in an Autosar configuration. 

Software interface requirements may demand using a defined CAN matrix. Since there will be, for example, a particular set of software units decoding such messages, direct traceability may be intuitive. 

Since Automotive SPICE<sup>®</sup> 4.0 SWE.3.BP only demands “ _…consistency and … traceability between the_ **_SW detailed design_** _and the SW requirements,_ ” but not to individual SW units in the detailed design or code directly. Therefore, creating dynamic models such as UML/SysML Sequence or Activity Diagrams and assigning it to the requirement does represent traceability to SW components and SW units (see Figure 3-2). Additionally, in practice the term “software unit” may sometimes erroneously be interpreted as the implementation of the software unit in source code. Nonetheless, this interpretation is not intended because the source code is the implementation solution of a software unit specified in the detailed design. 

**3.10.1.7 Strengthening of “SWE.3.BP3 Develop Software Units”** 

In SWE.3, BP3 emphasizes principles according to which the code will be developed, already reflecting such principles at coding time. In fact, there are coding principles that can be expected at CL1. Note 7 in SWE.3 suggests that such coding principles are, for instance, “no implicit type conversions,” “one entry and one exit point 





in subroutines,” and “range checks” or general design-by-contract. Moreover, coding principles that can be considered at CL1 relate to the robust, error-free and technically correct behavior of the final software product. Consequently, in SWE.4 software unit static verification and code reviews, respectively, can then also verify whether those coding principles have been adhered to. 

Examples for coding principles that can be expected at CL1: 

- no implicit type conversions (to avoid value range under-/overflows) 

- one entry and one exit point in subroutines (to avoid systematic faults) 

- encapsulation at the code level as opposed to, e.g, global visibility of variables 

(to avoid systematic faults) 

- defensive programming to mitigate systematic faults, e.g., 

   - range checks or general design-by-contract and 

   - an ‘enum’ in C, the values of which are being initialized with a certain Hamming distance to increase robustness against memory corruption. 

This supports the consideration of coding principles at an earlier point in time from a development lifecycle perspective. 

Note that this strengthening is not to introduce redundancy, nor is it overlapping, with CL2. Other coding principles to be considered regarding GP 2.2.1 are ones that are not generally necessary because they depend on the specific assessed context. The following examples for coding principles depending on the product business strategy (e.g., platform development) could be expected at CL2: 

- maintainability and comprehensibility by means of, e.g., naming conventions and commenting templates 

- portability 

- scalability 

- reusability 





This contrasts with a context about developing and maintaining a very customer-specific legacy product for only one particular application, whereby none of the above-mentioned principles would necessarily apply. 

A further advantage of strengthening SWE.3.BP2 is that it should now receive a greater attention by assessors. Previously, during assessments this BP was often rated as F based on the mere existence of code. 

# **3.10.2 Rating rules within the process** 

**3.10.2.1 Boundary of a software unit** 

## **Rating rules:** 

**[SWE.3.RL.1]** If a software unit in the detailed design is represented in the code by a cluster of programming language (sub-)routines but not by single atomic (sub-)routines, then SWE.3.BP1 and SWE.3.BP3 shall not be downrated. 

**3.10.2.2 Code metrics vs. programming language routine boundaries** 

Another consequence of the above is that code complexity metric results are not always a valid reason to determine the size and structure of programming language (sub-)routines that implement the software unit. Particularly, considering one single code metric alone for such a purpose should be avoided. 

Example: complexity according to McCabe<sup>1</sup> 

Original assumption: a value of MMcCabe > 10 is less comprehensible for programmers, testers, and reviewers, and has a higher likelihood of systematic faults. However, this 

> 1 Arthur H. Watson, Thomas J. McCabe, “Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric”, NIST Special Publication No. 500-235, 1996 





assumption cannot be considered generally true: code sample (a), below, reveals MMcCabe = 14 while code (b) reveals MMcCabe = 3. However, code (a) is more comprehensible and therefore maintainable than code (b). Moreover, it is not obvious why code sample (a) should be divided up further into smaller code pieces for the sole purpose of reducing MMcCabe `.` 

(a) MMcCabe = 14 

```
const String getMonthName (const int number)
{
  String result;
  switch (number)
  {
    case 1:  result = “Jan”;    break;
    case 2:  result = “Feb”;    break;
    …
    case 12: result = “Dec”;    break;
    default: result = “unknown month”;
   }
  return result;
}
```

(b) MMcCabe = 3 

```
const String getMonthName (const int number)
{
  string[] months = new string[]
  {
    “Jan”,
    “Feb”,
    …
    “Dec”
  };
char result[] = “unknown month”;
if ((number >= 1) && (number <= sizeof (months)))
  {
    result months[number – 1];
  }
  return result;
}
```





Therefore, a combination of selected code metrics will provide meaningful hints on where refactoring should – or not – be discussed to: 

- Achieve “clean”, comprehensible, and maintainable code 

- • Decide on the necessity of particular software unit verification measures (see SWE.4) 

This also means that if such a code metric combination exceeds a defined combined target but there is justifiably still no didactical or conceptual advantage in connection with the application domain knowledge and terminology, then the software unit boundary should not be redefined. Note, however, that this shall not be an excuse for unstructured code fragments. 

## **Rating rules:** 

**[SWE.3.RL.2]** If code metric targets for a programming language (sub-)routine are formally violated but there are reasonable context-specific arguments why the size and boundary of that routine are acceptable, then SWE.3.BP1 shall not be downrated. 

## **3.10.2.3 Dynamic behavior** 

For the description of the internal behavior of the software units, graphical representations (e.g., UML) and/or textual explanations abstracting from the implemented source code are to be used. 

## **Rating rules:** 

**[SWE.3.RL.3]** If a software unit is of such a low complexity from the technical application domain knowledge perspective that its dynamic behavior can be adequately described in text without use of a graphical notation, and only such a textual explanation is available, then SWE.3.BP2 shall not be downrated. 

# **3.10.3 Rating rules with other processes at level 1** 

None. 





# **3.11 SWE.4 Software Unit Verification** 

_The purpose is to verify that software units are consistent with the software detailed design._ 

# **3.11.1 General information** 

Software unit verification covers not only software unit testing aspects but also unit verification aspects such as static verification of units. 

## **3.11.1.1 The purpose of code coverage** 

As is clear from SWE.3 and SWE.4, the implementation of a software unit in the source code level shall be verified against the unit specification in the detailed design. A software unit’s source code level shall not be verified against the code itself as this does not prove if the unit works correctly according to the application domain logic. This would just prove that the code works as programmed, or that the compiler works correctly. 

A recurring question is whether during SWE.4 a 100% code coverage (e.g., statement coverage, branch coverage, MC/DC coverage) of the unit shall be achieved. 

Answer: 

Generally, the purpose is not to achieve a 100% coverage of all software unit code as a verification objective on its own. The purpose rather is to check if a particular test case did touch exactly those parts in the software unit code it was supposed to, based on the test case purpose and definition. In other words, code coverage represents accompanying information that helps judging completeness of the selected test cases. This means that code coverage alone is not a verification objective. See also ISO 262626:2018 _[ISO26262],_ clause 9.4.4 here. 

In Example 1 below, when testing `stateTransition1()` with the aim of checking whether the state change is performed entirely and correctly, a code coverage of 100% is expected. The reason is that 





in Example 1 each single state transition is represented by its own C++ method. 

In Example 2 below, however, when testing `stateChange()` with the same goal of checking whether the state change for `MY_EVENT1` is performed entirely and correctly, a code coverage of <100% is expected. The reason is there is only one single C++ method including all state changes represented by the various switch-case branches; therefore, the code relevant for `MY_EVENT1` is only a subset of the code. 

This is one of the reasons why SWE.4.BP2 requires a selection of unit test cases, supported by SWE.3.BP1 Note 1 stating that “ _a software unit in the detailed design may be, at the code level, represented by a single subroutine_ (e.g., Example 2) _or a set of subroutines_ (e.g., Example 1)”. 

Example 1: Possible state machine implementation for a class 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0157-04.png)


```
void stateTransition1()        void stateTransition2()
{                              {
    If(STATE_A == m_state)         If(STATE_B == m_state)
    {                              {
    exit_CURRENT_STATE();          exit_CURRENT_STATE();
    state = NEXT_STATE;            state = NEXT_STATE;
    entry_NEXT_STATE();            entry_NEXT_STATE();
    do_NEXT_STATE();               do_NEXT_STATE();
    }                               }
}                              }
```





## Example 2: Alternative state machine implementation 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0158-01.png)


```
void state_change (possibleEventsEnum event)  {
switch (m_state)
{
    case <stateName1>:
     if (MY_EVENT1 == event)
     {
        exit_ <stateName1>();
        m_state = <stateName4>;
        entry_ <stateName4>();
        do_ <stateName4>();
     }
    break;
    case <stateName2>:
     if (MY_EVENT2 == event)
     {
        exit_ <stateName2>();
        m_state = <stateName6>;
        entry_ <stateName6>();
        do_ <stateName6>();
     }
    break;
    default: // invalid state
}
```





# **3.11.2 Rating rules within the process** 

**3.11.2.1 Define software unit verification measures** 

## **Rating rules:** 

**[SWE.4.RL.1]** If it is made reasonably plausible based on context-specific arguments that a particular verification measure is not necessary, then SWE.4.BP1 shall not be downrated. 

## **3.11.2.2 Automation of verification measures** 

## **Rating rules:** 

**[SWE.4.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the verification measure definition, then SWE.4.BP1 shall be downrated. 

## **3.11.2.3 Exploratory testing vs. traceability/consistency** 

The state-of-the-art testing not only comprises testing derived from requirements, but also exploratory testing based on experience, such as “error guessing based on knowledge.” This is valuable as it adds to the quality of the product. Therefore, exploratory tests that are based on experience cannot, by definition, be traced or consistent with the software requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[SWE.4.RL.3]** If verification measures representing exploratory tests, which by definition cannot be traced to the detailed design or have no such traceability, then SWE.4.BP4 shall not be downrated. 

## **3.11.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 





# **3.11.3 Rating rules with other processes at level 1** 

**3.11.3.1 Verification measures selection vs. release plans** 

Verification measure selection can technically be done properly based on technical expertise with respect to the software product and design and based on experience. This may be the case even if the project’s release content is not well-defined. 

## **Rating rules:** 

**[SWE.4.RL.4]** If selection of verification measures is properly done but based on an inadequately or incompletely defined release content, then SWE.4.BP2 shall not be downrated. 





# **3.12 SWE.5 Software Component Verification and Integration Verification** 

_The purpose is to verify that software components are consistent with the software architectural design, and to integrate software elements and verify that the integrated software elements are consistent with the software architecture and software detailed design._ 

# **3.12.1 General information** 

## **3.12.1.1 The scope of SWE.5** 

For understanding the concepts of software unit integration and the standalone verification of software components, see subchapter 2.4. 

The term “integrated software” as used in the context SWE.5 refers to the sole technical software product, or sample, on which verification is performed. This term alone therefore 

- does not address documentation, 

- nor imply that SWE.4 must have been done prior to SWE.5 as a PAM does not represent a lifecycle model. 

# **3.12.2 Rating rules within the process** 

## **3.12.2.1 Verification measure definition** 

## **Rating rules:** 

**[SWE.5.RL.1]** If entry/exit criteria are reasonably specified for a set of verification measures, SWE.5.BP1 and SWE.5.BP2 shall not be downrated. 

## **3.12.2.2 Automation of verification measures** 

## **Rating rules:** 

**[SWE.5.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the 





verification measure definition, then SWE.5.BP1 or SWE.5.BP2, respectively, shall be downrated. 

## **3.12.2.3 Exploratory testing vs. traceability/consistency** 

The state-of-the-art testing not only comprises testing derived from requirements but also exploratory testing based on experience, such as “error guessing based on knowledge.” This is valuable, as it adds to the quality of the product. Therefore, exploratory tests that are based on experience cannot, by definition, be traced or consistent with the software requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[SWE.5.RL.3]** If verification measures representing exploratory tests, which, by definition, cannot be traced to the architectural design and have no such traceability, then SWE.5.BP6 shall not be downrated. 

## **3.12.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.12.3 Rating rules with other processes at level 1** 

**3.12.3.1 Verification measures selection vs. release plans** 

## **Rating rules:** 

**[SWE.5.RL.4]** If selection of verification measures is properly done but based on an inadequate or incomplete release plan, then SWE.5.BP3 shall not be downrated. 





# **3.13 SWE.6 Software Verification** 

_The purpose is to ensure that the integrated software is verified to provide evidence for compliance with the software requirements using verification measures consistent with the software requirements._ 

# **3.13.1 General information** 

The aim of software verification is to confirm that the integrated software is consistent with the software requirements, which means taking a black-box view of the software. The object-under-verification is the integrated software, not the verification environment. This implies that any verification environment can be applicable. 

# **3.13.2 Rating rules within the process** 

## **3.13.2.1 Verification measure definition** 

## **Rating rules:** 

**[SWE.6.RL.1]** If entry/exit criteria are reasonably specified for a set of verification measures instead of each verification measure, then SWE.6.BP1 shall not be downrated. 

## **3.13.2.2 Automation of verification measures** 

## **Rating rules:** 

**[SWE.6.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the verification measure definition, then SWE.6.BP1 shall be downrated. 

## **3.13.2.3 Exploratory verification vs. traceability/consistency** 

The state-of-the-art testing not only comprises testing derived from requirements but also exploratory testing based on experience, such as “error guessing based on knowledge.” This is valuable as it adds to the quality of the product. Therefore, exploratory tests that are 





based on experience cannot, by definition, be traced or consistent with the software requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[SWE.6.RL.3]** If verification measures representing exploratory tests, which, by definition, cannot be traced to the software requirements, have no such traceability, then SWE.6.BP4 shall not be downrated. 

**3.13.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.13.3 Rating rules with other processes at level 1** 

**3.13.3.1 Verification measures selection vs. release plans** 

## **Rating rules:** 

**[SWE.6.RL.4]** If selection of verification measures is properly done but based on an inadequate or incomplete release plan, then SWE.6.BP2 shall not be downrated. 





# **3.14 VAL.1 Validation** 

_The purpose is to provide evidence that the end product, allowing direct end user interaction, satisfies the intended use expectations in its operational target environment._ 

# **3.14.1 General information** 

## **3.14.1.1 Motivation behind the process purpose** 

The process VAL.1 Validation centers around “intended use,” thereby addressing the product’s end users. It therefore excludes looking at pure embedded software products, an ECU, or a drive (comprising a motor and an ECU) – none of which provides a direct end user interface. 

In the absence of legal requirements (e.g., a maximum closing force of 100N for window regulators, or homologation requirements), the target expectations behind validation may be of an exploratory, or even subjective, nature. 

Example 1: Automatic transmission as a mechatronic system 

Meeting the defined gear-shifting time constraints is considered “verification,” given that these can be measured objectively. In contrast,  providing an adequate gear-shifting feeling is a “validation” concern, as it requires feedback from end users or their representatives. 

Example 2: Automatic side door access systems 

There are no legal closing force requirements. Therefore, how much closing force represents an intolerable user harm considering the concrete inertia, kinematics, spring rates, and thickness of rubber seals, etc. is a matter of “validation”, such as by means of accident simulations. In contrast, the angle at which the automatic door movement support is to be triggered is a matter of decision which can be objectively measured, thus representing “verification.” 





Note that the possibility of being able to write up a requirement in the first place does not serve as a distinction criterion for differentiating between verification and validation. This is to say, it is not possible to argue it is about verification whenever one is able to specify a requirement. Related to the two examples above, a requirement could still be written about: 

- 1) defining certain max. acoustics and vibration to express a gear-shifting “feeling,” 

- 2) or a maximum closing force, respectively. 

Still, determining whether these requirements are “adequate” would be a matter of validation because they must be approximated. This is because of limitations, and the nature, of requirements engineering in terms of dealing with potentially unidentified needs, or identification of appropriate requirements only in an iterative manner. 

# **3.14.2 Rating rules within the process** 

## **3.14.2.1 Validation measure definition** 

## **Rating rules:** 

**[VAL.1.RL.1]** If entry criteria are reasonably specified for a set of validation measures instead of each individual validation measure, then VAL.1.BP1 shall not be downrated. 

## **3.14.2.2 Exploratory validation vs. traceability/consistency** 

Exploratory validation measures that are based on experience cannot, by definition, be traced or consistent with stakeholder requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[VAL.4.RL.2]** If validation measures representing exploratory tests, which, by definition, cannot be traced to requirements, 





have no such traceability, then VAL.1.BP4 shall not be downrated. 

## **3.14.2.3 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

- **3.14.3 Rating rules with other processes at level 1** 

**3.14.3.1 Validation measures selection vs. release plans** 

## **Rating rules:** 

**[VAL.1.RL.3]** If selection of validation measures is properly done but based on an inadequate or incomplete release plan, then VAL.1.BP2 shall not be downrated. 





# **3.15 MLE.1 Machine Learning Requirements Analysis** 

_The purpose is to refine the machine learning-related software requirements into a set of ML requirements._ 

# **3.15.1 General information** 

The Machine Learning Requirements Analysis process uses the software requirements that were processed in the Software Requirements Analysis process and the elements of the software architecture as an input. 

Results of this analysis are specified functional and non-functional Machine Learning requirements (ML requirements) including Machine Learning data requirements (ML data requirements). 

# **3.15.2 Rating rules within the process** 

Since the ML requirements belong to the group of software requirements, the rating recommendations from SWE.1 Software Requirements Analysis process should be considered here (see 3.8). 

ML requirements are derived from the software requirements categorized to be implemented in an ML-based software element. ML requirements consist of ML data requirements that are the main input for the SUP.11 Machine Learning Data Management and other ML requirements which are input for the other MLE processes. 

ML data requirements shall address: 

- data characteristics to be covered and their expected properties (e.g., distributions, accuracies, resolution, etc.) 

- non-functional requirements (e.g., regarding labeling quality, integrity of data) 

- structure, format and origin of ML data 

Other ML requirements should address: 





- functional parts to be implemented for training and testing the ML model 

- hardware-related ML functions 

- receiving signals from electronic sensors 

- non-functional requirements for training and deployment (e.g., performance, quality requirements) 

ML requirements must be granular, understandable, and verifiable. Unclear or generic requirements have to be clarified with the system or software requirement owner. 

## **Rating rules:** 

**[MLE.1.RL.1]** If data characteristics or non-functional requirements of the ML data requirements are not addressed, then MLE.1.BP1 shall not be rated higher than P. 





# **3.16 MLE.2 Machine Learning Architecture** 

_The purpose is to establish an ML architecture supporting training and deployment, consistent with the ML requirements, and to evaluate the ML architecture against defined criteria._ 

# **3.16.1 General information** 

The goal of this process is to establish an ML architecture. The ML architecture must be designed in response to the problem that the ML model is intended to address. ML models are very good at identifying patterns, but some are better suited for specific problems than others. As an example, often convolutional neural networks are used for object detection. 

The ML architecture must contain all necessary ML architectural elements like hyperparameter ranges and initial values, details of the ML model, and possible other software parts which are necessary for MLE.3 Machine Learning Training. 

For the ML architecture, the resource consumption objectives are required to be derived from ML requirements for all resource-critical elements and may differ between the trained ML model and the deployed ML model. 

The training is often done in a specific training environment defined in the ML training and validation approach (see MLE.3). Also, for this environment resource consumption objectives should be defined to ensure feasibility of the ML architecture. 

# **3.16.2 Rating rules within the process** 

The ML architecture must consider not only the ML model itself but also any potential additional software required to train, deploy, and test the ML model. 





Typical examples of necessary ML architectural elements are preand postprocessing components like data augmentation and ground truth evaluation. It should also be considered that some of these ML architectural elements are required for training but will not be available once the ML model is deployed. Such (classical) software components should be developed according to SWE.3 Software Detailed Design and Unit Construction and SWE.4 Software Unit Verification. Evaluation of these ML architectural elements (e.g., preand postprocessing) should be documented. 

Often different ML models are considered and trained. Hyperparameters like learning rate, loss function, model depth, regularization constants will allow the configuration of the ML model. The rationale for different hyperparameters and initial values should be provided and the decisions taken documented. 

The ML architecture also has to consider the interfaces between the different ML architectural elements. Typically, interfaces are documented in terms of name, type, range, default value, unit, resolution, and direction. 

## **Rating rules:** 

**[MLE.2.RL.1]** If the ML architecture does not consider elements necessary to train, deploy, and test the ML model, then MLE.2.BP1 shall not be rated higher than P. 





# **3.17 MLE.3 Machine Learning Training** 

_The purpose is to optimize the ML model to meet the defined ML requirements._ 

# **3.17.1 General information** 

Machine Learning uses an ML model capable of performing a functional mapping of an input to an output tensor of data. The quality of the mapping is optimized by adjusting internal parameters of the ML model until the deviation of output tensors from expected values is better than a predefined threshold. Usually, these parameters are the weights of a weighted sum or average as input to the activation function of a neuron and the hyperparameters as defined by the ML architecture (see MLE.2). 

Even simple tasks lead quickly to a high-dimensional optimization problem, because the number of weights depends on the sizes of input and output tensors, the number of layers, and other aspects. Therefore, the training process of a ML model consumes high amounts of memory and computing power and even more if floating point operations are needed. 

ML validation as part of the training process supports the optimization of the hyperparameters during MLE.3 Machine Learning Training. The term “validation” has a different meaning than VAL.1. 

Due to the complexity of the task, the training process is usually an iterative process which can require changes of the ML architecture (see MLE.2), the ML training and validation approach, or the ML training and validation data set. ML training might present certain challenges, including overfitting, underfitting, or biases in the data, which could impact the performance of the model. Even with experience, it cannot be ensured from the beginning that a defined ML architecture achieves the required quality immediately with the first training. Therefore, iterative changes are not an indication of failure with MLE.2 or MLE.3 but an inherent part of the process to establish an ML model which eventually satisfies all ML requirements. 





The data set for ML training and validation must be created from the ML data collection provided by SUP.11 according to the ML training and validation approach. Deviating leads to training results that are not ensured to meet the ML requirements. 

# **3.17.2 Rating rules within the process** 

Machine learning training requires already for achievement of PA 1.1 a careful preparation of the training environment. Especially the required HW resources and optimization approaches need to be defined to achieve the targeted optimum in a reasonable time while preventing problems like overfitting. 

The data set for ML training and validation of the achieved capability of the ML model in the training cycle must be carefully selected based on predefined criteria to support the training goal and prevent common problems (e.g., bias). Be aware that a separate data set for ML training and validation is not necessarily required at the start of training for some ML validation approaches (e.g., k-fold cross validation). If validation is required for the training process, dedicated validation data must be available. 

## **Rating rules:** 

**[MLE.3.RL.1]** If the ML training and validation approach uses validation techniques that do not require separated ML training and validation data sets at the start of ML training, then MLE.3.BP1 shall not be downrated. 





# **3.18 MLE.4 Machine Learning Model Testing** 

_The purpose is to ensure compliance of the trained ML model and the deployed ML model with the ML requirements._ 

# **3.18.1 General information** 

The Machine Learning Model Testing process focuses on testing the agreed upon trained ML model to ensure compliance with the ML requirements. Therefore, an ML test approach is specified and an ML test dataset is created from the ML data collection provided by SUP.11 based on ML data requirements. After successfully testing the trained ML model, a deployed ML model is derived and tested as well. 

The deployed ML model will be integrated into the target system and may differ from the trained ML model, which often requires powerful hardware and uses interpretative languages. 

Testing an ML model is done by comparing results of test data computed using the trained or deployed ML model with expected results and non-functional ML requirements (e.g., KPIs) with defined pass/fail criteria specified in the ML test approach. 

ML test results supplying a meaningful summary of the computed results for the used test data are required evidence for test execution. 

The test data set has to be created from the ML data collection provided by SUP.11 according to the ML test approach. 

The ML test data set shall be used for final testing of the trained ML model and the deployed ML model and must not be used for training. This means that no major changes/optimization are performed based on the ML test data set. Because with every optimization some information over the data set leaks into the model quickly resulting in overfitting to the used data set. 

If the test fails and optimization of the ML model is needed, it must be verified that the ML test data set is still reliable to ensure 





compliance with the ML requirements; hence, a change of the ML test data set might be needed. 

# **3.18.2 Rating rules within the process** 

## **3.18.2.1 ML test approach** 

In general, all ML testing activities should be in line with the ML test approach. 

## **Rating rules:** 

**[MLE.4.RL.1]** If the ML test data set is used to perform major changes/optimization of the ML model, then MLE.4.BP1 shall not be rated higher than P. 





# **3.19 HWE.1 Hardware Requirements Analysis** 

_The purpose is to establish a structured and analyzed set of hardware requirements consistent with the system requirements and the system architectural design._ 

# **3.19.1 General information** 

## **3.19.1.1 Scope of the HWE processes** 

See subchapter 2.3.1. 

**3.19.1.2 Iterative vs. incremental development** 

Normally the functional content of the product changes iteratively and evolves incrementally across releases. The term “increment” can be understood as adding a feature or element that did not exist before (analogy: building a house). The term “iteration” can be understood as refining, or adapting, an existing feature or element (analogy: a sculptor working on a sculpture). 

Therefore, the complete set of requirements of the end product does not necessarily have to be available at the project start. Rather, release scopes agreed with the customer will define increments and iterative rework. In this respect, requirements creation can be driven by release definitions over time. 

# **3.19.2 Rating rules within the process** 

## **3.19.2.1 Hardware development without system requirements** 

In case of hardware development only, the hardware requirements may refer directly to the stakeholder requirements. Consequently, consistency and bidirectional traceability must be ensured between stakeholder requirements and hardware requirements. 

**Rating rules:** 

**[HWE.1.RL.1]** In the case of hardware development only, if the traceability and consistency from hardware requirements to stakeholder requirements is established then HWE.1.BP5 shall not be downrated. 





**[HWE.1.RL.2]** If hardware requirements are not derived from system requirements but from platform requirements, then HWE.1.BP1 shall not be downrated. 

**[HWE.1.RL.3]** If hardware requirements are not derived from system requirements but from stakeholder requirements that do not affect system requirements or architecture and this is agreed with hardware and system representatives, then HWE.1.BP1 shall not be downrated. 

## **3.19.2.2 Structuring of requirements** 

Hardware requirements can be grouped or categorized to support an overview and prioritization. See also subchapter 2.3.3.2 here. 

## **Rating rules:** 

**[HWE.1.RL.4]** If “functional” and “non-functional” are the only requirements categorization or classification criterion, then HWE.1.BP2 shall be rated as N. 

## **3.19.2.3 Requirements mapping to releases** 

A possible approach to prioritizing requirements is the allocation of requirements to releases. The usage of such an approach will imply that the content of the next and future releases is defined. 

## **Rating rules:** 

**[HWE.1.RL.5]** If there is no direct evidence of prioritization of the hardware requirements, but a separate release plan is consistently mapping these hardware requirements to the future releases, then HWE.1.BP2 shall not be downrated. 

**[HWE.1.RL.6]** If the hardware requirements that are mapped to a particular release do not match with the system requirements mapped to the same release, then HWE.1.BP2 shall be downrated. 

## **3.19.2.4 Analysis of requirements** 

The indicator HWE.1.BP3 requires “ _Analyzing hardware requirements. …and to support project management regarding project estimates.”_ This means, for example: 





- A set of 100 requirements exists. An analysis was done together with the project manager during a project progress meeting. As a result, 20 out of the 100 requirements were decided not to be used, therefore being attributed as “rejected” with an accompanying comment providing expectations. 

- A set of 10 requirements were planned for the next release. The development team reports to the project manager that this is no longer feasible due to resource constraints. The decision is not to change the status of those 10 requirements but to reallocate them to future releases. This can be evidenced by a comparison of the release plans (which is the process context of MAN.3 but not HWE.1). 

Analysis of requirements can be done by means of using, for example, tool-based attributes, or comments added to the requirements text. 

The analysis of hardware requirements is the basis for a correct implementation. Even though requirements sometimes appear very simple, a well-founded analysis has to be conducted for those requirements. The scope and appropriateness of the analysis depends on the context of the product (e.g., platform). The results of analysis can vary from a simple attribute to a complex simulation or the building of a demonstrator to evaluate the feasibility of hardware requirements. 

The reason for having associated this BP with the supporting of project management regarding project estimates is the following: revising hardware requirements by means of an analysis may (re)define the scope of work. Once this solution is settled, HWE.4 will select verification measures for addressing exactly that problem space. In other words, HWE.4 itself does not change that problem space, therefore does not alter the overall project’s scope of work. 

**Rating rules:** 

**[HWE.1.RL.7]** If analysis results of requirements are not demonstrated by means of separate analysis reports or review 





records but by means of, e.g., tool-supported attributes or toolsupported commenting, then HWE.1.BP3 shall not be downrated. 

**[HWE.1.RL.9]** If the analysis of hardware requirements with respect to technical feasibility is covered by risk management, then HWE.1.BP3 shall not be downrated. 

**[HWE.1.RL.10]** If the analysis results of hardware requirements regarding impact on estimates are communicated but not consistently used by project management, then HWE.1.BP3 shall not be downrated. 

## **3.19.2.5 Traceability and consistency** 

HWE.1.BP5 offers the possibility of having two paths for traceability: 

- a) between hardware requirements and system architectural design (SYS.3) 

- b) between hardware requirements and system requirements (SYS.2) 

However, redundancy, namely using the two traceability paths for the very same hardware requirement at the same time, is neither intended by this BP nor meaningful. Furthermore, it is not intended to express that all or most of the hardware requirements should be traced to system requirements directly as a default. Which path appears more appropriate must depend on the actual content of the hardware requirement itself. 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.19.3 Rating rules with other processes at level 1** 

None. 





# **3.20 HWE.2 Hardware Design** 

_The purpose is to provide an analyzed design, that is suitable for manufacturing, and to derive production-relevant data._ 

# **3.20.1 General information** 

## **3.20.1.1 Scope of the HWE processes** 

See subchapter 2.3.1. 

- **3.20.1.2 Why no extra processes for HW architectural design and HW detailed design?** 

In hardware engineering practice: 

- HW architectural design begins at the block diagram level, being the starting point for the detailed design. Detailed hardware design is the level of information from which physical HW instances can be created, i.e., initial block diagrams do not reveal that level of detail. 

- The entire HW design process is performed iteratively. Technical details that originate from lower design levels like schematics or layout (detailed design) might be added to block diagram models (architectural design) to provide further information for distinct verification and testing that are aimed to be done at the architectural level. 

Also, note that the following assumptions would not serve as a motivation for separating HW architectural and detailed design at the level of a PRM: 

   - 1) “In their development processes companies may have extra activities for architectural and detailed design, mostly done iteratively with HW detailed design.” 

- A PRM/PAM does not represent a lifecycle model (see Automotive SPICE<sup>®</sup> 4.0 subchapter 3.3.4) 

- A PRM/PAM is at the process-WHAT-level, while processes in companies are at the process-HOW-level. Therefore, it is the 





assessor’s responsibility to map Assessment Indicators in a PAM to the assessed context (see Automotive SPICE<sup>®</sup> 4.0 subchapter 3.3.3) 

   - 2)  “Two processes would provide a better overview, meaning a more orderly partitioning of topics.” 

- A PRM/PAM – by definition – does not represent a lifecycle model. Therefore, it is the assessor’s responsibility to map Assessment Indicators in a PAM to information presented by projects and organizational units (see Automotive SPICE<sup>®</sup> 4.0 subchapter 3.3) 

Also note that this HWE PRM/PAM does not represent an ECU level (see subchapter 2.3.2). 

For these reasons, at the level of a PRM, there is no necessity to separate HW architectural design and HW detailed design into two processes. The BPs needed to assess architectural and detailed design remain within HWE.2. 

This is also consistent with the following models: 

- ISO 26262-5:2018 

- Swedish Standard SS 7740:2018<sup>2</sup> 

- PISA<sup>3</sup> 

- 2 The choice of the Swedish Standard SS 7740:2018 (being a PRM/PAM aiming for integrating elements from Automotive SPICE® PRM v 4.5 and PAM v2.5, and particular process-related clauses in ISO 26262:2011 1<sup>st</sup> Ed) was to also have a single hardware design process only (SE.ENG.5). This single process comprises BPs for both hardware architectural design and hardware detailed design. 

- 3 In the PISA model (Process Improvement Scheme for Automotive, as proposed by the System & Software Evaluation Centre, National Research Council of Italy), the “hardware segment” consists of four processes. Only one of them “ _…pertains to the definition of electronics design, including the preparation of the physical layout_ ”, namely HW1. There is no separation into HW architectural design and hardware detailed design at the process level; a distinction between HW architectural and detailed design is internal to HWE.1. 





## • AIDA<sup>4</sup> 

**3.20.1.3 Analysis of the hardware design (BP4) vs. HWE.3** 

A note in HWE.2.BP4 explains that techniques for analyzing the hardware design can be, for instance, simulations, calculations, or analytical approaches. These techniques are also admissible for verification measures in the context of HWE.3. This might raise the questions whether HWE.2.BP4 and HWE.3 are somewhat redundant, and if the process purposes HWE.2 and HWE.3 are overlapping. However, this is not the case: 

- HWE.3 verifies if a given physical (production data compliant hardware sample reveals the characteristics defined by the hardware design. This means, the “object-under-verification” is the physical hardware sample. 

- In contrast HWE.2.BP4 determines whether the hardware design itself, i.e., documented information such as schematic and layout etc., is appropriate. This means, the “object-under-analysis” is not a physical hardware sample but documentation representing the design decisions. 

The reason for having associated this BP with the supporting of project management regarding project estimates is the following: revising hardware design solutions because of a design analysis may (re-)define the scope of work. Once this solution is settled, HWE.3 will select verification measures for addressing exactly that solution space. In other words, HWE.3 itself does not change that solution space and thus does not alter the overall project’s scope of work. 

> 4 Similarly to the Swedish standard SS7740, the Italian AIDA model explains itself both as a reference for reaching compliance with ISO 26262:2018 and as a PAM for processes assessment. It defines a single PRM process “hardware design,” i.e. no separation of a HW architectural and detailed design; the process “hardware architectural metrics” only covers the ISO 26262 _[ISO26262]_ clauses on HW architectural metrics and evaluation of safety goal violations due to random hardware failures. 





- **3.20.1.4 ISO 26262 “Evaluation of HW elements” is not an alternative for HWE.3 and HWE.4** 

The processes HWE.3 and HWE.4 

- do not take a single HW element perspective. This is because the term ‘hardware element’ can denote a HW part, a HW component, or the complete hardware (see glossary). 

- They are not restricted to safety-related products or contexts, so for hardware development the HWE processes represent what ISO 26262 calls “evidence of compliance with standards that support quality management” (ISO 26262-8:2018 _[ISO26262],_ clause 5.3.2, example 2). 

Clause 13 in ISO 26262-8:2018 _[ISO26262]_ addresses how to proceed with a procured individual HW element that is supposed to be used in a safety-related product. Therefore, hardware part evaluation according to ISO 26262-8:2018 _[ISO26262],_ clause 13 is complementary to HWE.3 and HWE.4 and does not contradict them. 

## **3.20.1.5 Communicate agreed hardware architecture and hardware detailed design** 

Apart from verification personnel, further important stakeholders can be manufacturing. Integrating this party in the information flow supports ensuring that Special Characteristics and relevant production data are properly verified and controlled in production. 

# **3.20.2 Rating rules within the process** 

## **3.20.2.1 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.20.3 Rating rules with other processes at level 1** 

None. 





# **3.21 HWE.3 Verification against Hardware Design** 

_The purpose is to ensure that the production data compliant hardware is verified to provide evidence for its compliance with the hardware design._ 

# **3.21.1 General information** 

## **3.21.1.1 Scope of the HWE processes** 

See subchapter 2.3.1. 

## **3.21.1.2 General explanation** 

Integration in terms of software lifecycle processes is understood as a stepwise assembly of a product, and performing tests alongside or in between the assembly steps. This notion is not always applicable per se to hardware development. Rather, a HW often is fully assembled first, and then HW testing is performed on the fully assembled hardware by, for instance, using measuring points inside the HW to test the inputs and outputs with variations. 

Furthermore, testing of a single HW element always includes the testing of the interfaces as such tests need electrical input signals and output load. This implies that “testing a single HW element in isolation” inherently includes “testing the interfaces between HW elements,” as they are not conceptually distinct elements. 

The notion of “reusing HW components” might be understood as integrating a physical – and already verified – HW component. However, reusing a HW component is not a “physical activity” in the sense that a HW component is “taken off the shelf and soldered onto a PCB.” Instead, this refers to reusing parts of HW design drawings or models during the creation of the HW design. 

Examples: 

- A voltage measurement solution is taken from an earlier schematic design, or from a model database, and placed into another schematic. 

- A model library contains components for re-use in the chip design. 





This will also require verification of the “re-used” HW component as the influences of the rest of the (new) surrounding hardware must be considered. 

Thus, in order to avoid confusion and speculation the term “integration” is not used in the context of HWE.3. 

The processes HWE.3 and HWE.4 can be mapped to ISO 262625:2018 _[ISO26262],_ clause 10. 

**3.21.1.3 Rationale for BP “Ensure use of compliant samples”** 

What would be the consequences if HWE.3 did not have this base practice? 

- Upon not-OK verification results one would not know whether this is due to design flaws or production (or sample construction workshops, as applicable) errors. The latter is not in the scope of the HWE PRM/PAM (see subchapter 2.1.1). SPICE models remain PRMs/PAMs for development. 

- It would be economically disadvantageous to spend effort on HWE.3 just find out later that this was wasted because the verification was performed on an incorrect sample in the first place. (Note that this is not an argument at the abstraction level of a PRM/PRM, however still a reasonable one.) 

In reality: 

- Sample construction workshops (German: “Musterbau”) sometimes deliver samples that are not compliant (e.g., the exact soldering paste might not have been available, or because of the manual activities). 

- Electronics production generally has varying manufacturing quality, or even deviations, even in the presence of state-of-theart production quality plans, production traceability, etc. 

For these reasons, it is necessary to include an "interfacing base practice" within HWE.3 to ensure that the delivered sample matches the specifications of the ordered sample (means: hardware production data compliant). To satisfy HWE.3.BP3, one out of many 





possibilities certainly is, for example, EOL testing. However, as mentioned above, such processes or aspects are not in the scope of HWE PRM/PAM. 

Comparison with configuration management: 

This BP could be viewed as some sort of “HW baseline integrity check” and therefore be replaced by an editorial pointer to the Automotive SPICE<sup>®</sup> process SUP.8. However, SUP.8 encompasses more than just a single baseline audit base practice. In addition, the definition of a “HW baseline” (which is another base practice in SUP.8) actually happens in the context of HWE.2. For better usability and intuitiveness of the HWE PRM/PAM, the respective BPs in HWE.3 and HWE.4 are introduced, and kept, instead of pointers to SUP.8. 

**3.21.1.4 The meaning of stepwise hardware integration testing** 

There is no conceptual distinction between “testing a single HW element” and “testing interfaces between HW elements” as explained above. Therefore, examples on how to understand the suggestion of “stepwise verification” as stated in HWE.3.BP1 Note 2 are 

- additional measuring points used only for the purpose of checking internal signals (e.g., for boundary scan tests, contacts for needle bed adapter in production test); 

- power supply module testing: 

   - connecting a power supply (with current limiting) to the PCB 

   - measuring the voltage at the power supply test points on the PCB to ensure that the correct voltage levels are being supplied. 

   - checking for any abnormal heating of components on the power supply circuit. 

- **3.21.1.5 Verification measures do not require using identical hardware samples** 

The need for physical hardware samples depends on the actual content of the verification measure. There are verification measures 





that do not require – or cannot even be performed on – physical hardware samples, such as calculations, simulations, reviews, and analyses; still, simulation models can be improved based on measurements with real physical samples. 

This is why HWE.3.BP2 “Ensure use of compliant samples” is distinct from HWE.3.BP4 “Verify hardware design.” As per BP text, the latter does not demand using physical samples. Correspondingly, the former only implies that if physical samples will be needed, then they shall be production data compliant. 

## **3.21.1.6 Specify verification measures** 

HWE.3.BP1 requires the identification of the necessary verification infrastructure and environment setup. This may be supported using simulation of the environment. This environment can be hardwarein-the-loop simulation, vehicle network simulations, or digital mockups. 

Verification results can support the updating of simulation models. **3.21.1.7 Verification logs as evidence for verification results** 

A large amount of logged data may be generated, which will be available via, for example, verification logs. Also, if verification is performed manually, the results may be provided in different levels of detail. 

Verification results need to be meaningfully abstracted or derived from such log data. Still, for BP6 “Summarize and communicate,” the verification results will need to be further summarized. 

# **3.21.2 Rating rules within the process** 

## **3.21.2.1 Verification measure definition** 

## **Rating rules:** 

**[HWE.3.RL.1]** If entry/exit criteria are reasonably specified for a set of verification measures instead of each individual verification measure, then HWE.3.BP1 shall not be downrated. 





## **3.21.2.2 Automation of verification measures** 

## **Rating rules:** 

**[HWE.3.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the verification measure definition, then HWE.3.BP1 shall be downrated. 

## **3.21.2.3 verification vs. traceability/consistency** 

The state-of-the-art testing not only comprises testing derived from requirements, but also exploratory testing based on experience, such as “error guessing based on knowledge.” This is valuable as it adds to the quality of the product. Therefore, exploratory tests that are based on experience cannot, by definition, be traced or consistent with the hardware requirements. 

Still, traceability is needed between exploratory test cases and their results. 

## **Rating rules:** 

**[HWE.3.RL.3]** If verification measures representing exploratory tests, which, by definition, cannot be traced to the hardware design, have no such traceability, then HWE.3.BP4 shall not be downrated. 

## **3.21.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

# **3.21.3 Rating rules with other processes at level 1** 

**3.21.3.1 Verification measures selection vs. release plans** 

## **Rating rules:** 

**[HWE.3.RL.4]** If selection of verification measures is properly done but based on an inadequate or incomplete release plan, then HWE.3.BP3 shall not be downrated. 









# **3.22 HWE.4 Verification against Hardware Requirements** 

_The purpose is to ensure that the complete hardware is verified to provide evidence for compliance with the hardware requirements._ 

# **3.22.1 General information** 

## **3.22.1.1 Scope of the HWE processes** 

See subchapter 2.3.1. 

**3.22.1.2 BP “Ensure use of compliant samples”** 

Why is this base practice also needed in HWE.4? Will the samples used for HWE.3 not be the same as the ones used in HWE.4? This might be but generally is not the case. From a HW development lifecycle perspective, reasons are, for instance: 

- In early development phases breadboards are used which are typically not used anymore in the context of HWE.4. 

- The samples for HWE.3 and HWE.4 do not always have the same assembly placement/mounting options (German: “Bestückung”) due to different verification goals, verification environments, and HW delivery purposes in HWE.3 and HWE.4 _._ 

- **3.22.1.3 Why HWE.4 does not require samples whose compliance to the HW design have been verified** 

It is not necessary to use the very same physical samples for both HWE.3 and HWE.4. Reason: 

The BP “Ensure use of production data-compliant samples” exists in both HWE.3 and HWE.4. It ensures detecting varying manufacturing quality, or even manufacturing deviations to make sure that these are tolerable enough for samples to be used for verification. As long as this is the case for any sample, in fact different samples may be used in HWE.3 and HWE.4, respectively. In other words: the very same sample does not necessarily need to undergo both HWE.3 





and HWE.4; if HWE.3 verifies a production data-compliant sample X is compliant with the hardware design, then it can be concluded that another production data-compliant sample Y, which successfully underwent HWE.4, automatically is design-compliant, too (and vice versa). 

Also remember that a PAM is not a lifecycle model and therefore cannot predefine any order of processes or sample processing (see Automotive SPICE<sup>®</sup> PRM and PAM subchapter 3.3.4). However, both design compliance and hardware requirements compliance must still be proven by means of physical samples. 

## **3.22.1.4 Verification measures do not require using identical hardware samples** 

The need for physical hardware samples depends on the actual content of the verification measure. There are verification measures that do not require –or cannot even be performed on – physical hardware samples, such as calculations, simulations, reviews, and analyses; still, simulation models can be improved based on measurements with real physical samples. 

This is why HWE.4.BP2 “Ensure use of compliant samples” is distinct from HWE.3.BP4 “Verify hardware design”. As per BP text, the latter does not demand using physical samples. Correspondingly, the former only implies that if physical samples will be needed, then they shall be production data compliant. 

**3.22.1.5 Specify verification measures** 

HWE.4.BP1 requires the identification of the necessary verification infrastructure and environment setup. This may be supported using simulation of the environment. This environment can be hardwarein-the-loop simulation, vehicle network simulations, or digital mockups. 

Verification results can support the update of simulation models. 

**3.22.1.6 Verification logs as evidence for verification results** 

A large amount of logged data may be generated and made available, for example, via verification logs. Also, if verification is 





performed manually the results may be provided in different levels of detail. 

Verification results need to be meaningfully abstracted or derived from such log data. Still, for the purpose of BP6 “Summarize and communicate,” the verification results must be summarized further. 

**3.22.1.7 Analysis of the hardware design (BP4) vs. HWE.3** 

See subchapter 3.20.1.3. 

# **3.22.2 Rating rules within the process** 

**3.22.2.1 Verification measure definition** 

## **Rating rules:** 

**[HWE.4.RL.1]** If entry/exit criteria are reasonably specified for a set of verification measures instead of each individual verification measure, then HWE.4.BP1 shall not be downrated. 

**3.22.2.2 Automation of verification measures** 

## **Rating rules:** 

**[HWE.4.RL.2]** If a verification measure is automated and the correctness, completeness, and consistency of the corresponding scripts and programs are not addressed in the verification measure definition, then HWE.4.BP1 shall be downrated. 

## **3.22.2.3 Exploratory verification vs. traceability/consistency** 

The state-of-the-art testing comprises not only of testing derived from requirements but also exploratory testing based on experience, such as “error guessing based on knowledge”. This is valuable as it adds to the quality of the product. Therefore, exploratory tests that are based on experience cannot, by definition, be traced or consistent with the hardware requirements. 

Still, traceability is needed between exploratory test cases and their results. 





## **Rating rules:** 

**[HWE.4.RL.3]** If verification measures representing exploratory tests, which, by definition, cannot be traced to the hardware requirements, have no such traceability, then HWE.4.BP5 shall not be downrated. 

## **3.22.2.4 Traceability and consistency** 

See also subchapter 3.3.1 of SYS.1 and 2.3.4 here. 

**3.22.3 Rating rules with other processes at level 1** 

**3.22.3.1 Verification measures selection vs. release plans** 

## **Rating rules:** 

**[HWE.4.RL.4]** If selection of verification measures is properly done but based on an inadequate or incomplete release plan, then HWE.4.BP3 shall not be downrated. 





# **3.23 SUP.1 Quality Assurance** 

_The purpose is to provide independent and objective assurance that work products and processes comply with defined criteria and that non-conformances are resolved and further prevented._ 

# **3.23.1 General information** 

As stated in the purpose, the quality assurance process covers all independent quality assurance activities for relevant work products (i.e., not just software source code) and processes based on defined criteria. 

Note that agile methods and practices are not in conflict with Automotive SPICE<sup>®</sup> . For further details see also subchapter 2.5.2. 

Quality assurance must also be extended to the quality of supplier deliveries according to the project scope and context. Supplierrelated quality assurance activities must be clearly identified and may also include assessments. 

# **3.23.2 Rating rules within the process** 

## **3.23.2.1 Ensure independence of quality assurance** 

Independence of quality assurance means that it must be unbiased and free of conflict of interest. 

This relates also to the four-eyes principle, such as self-monitoring of the author of a work product is not sufficient. Additionally, independent quality assurance (e.g., a quality engineer role) within the project must not be taken by the project manager or a developer of the same project; however, they may take such responsibilities in a different project. 

In teams where independence in terms of organizational structure cannot be effectively ensured (e.g., small organizations), as a minimum independent reporting and escalation paths must be established to the appropriate levels of management. This is also valid if quality assurance activities are performed by externally contracted persons. 





Another perspective related to independence beyond organizational structure is the financial or resources perspective. Authority for financial decisions may negatively influence seemingly adequate operational or organizational independence. 

## **3.23.2.2 Define criteria for quality assurance** 

Criteria for quality assurance including the appropriateness of work products and process performance shall be identified based on the project context. The criteria may consider internal rules and expectations, but also external inputs such as customer requirements and standards. 

From the identified criteria, methods for ensuring the quality of all relevant work products and processes are to be decided on. 

## **3.23.2.3 Assure quality of work products** 

To assure the quality of work products, typically work product reviews (e.g., peer review, walkthrough, inspection) as verification methods are performed. These reviews are based on predefined review methods and criteria.  The review participants must further possess sufficient expertise to review the work products (e.g., testers may review the requirements to ensure testability). The review participants need to be documented. 

In practice, quality engineers may also participate in selected work product reviews of the system and software engineering processes. This may raise the effectiveness of performing the reviews and controlling the quality of work products. However, non-participation of quality engineers in such reviews does not necessarily lead to a weakness in BP3 if there are other ways established to assure and control these work products by the independent quality assurance. 

By evaluating SUP.1 BP3, evidence shown during the system and software engineering process interviews may be also considered. This means weaknesses identified related to ensuring the consistency of the system or software engineering related work products may be considered during evaluation of this base practice. 





## **Rating rules:** 

**[SUP.1.RL.1]** If activities for work product quality assurance do not make use of any type of review-oriented method, then BP3 shall be downrated. 

**[SUP.1.RL.2]** If quality assurance of work products checks for pure existence of work products only without considering any criteria for content correctness and structure, then BP3 shall not be rated higher than P. 

**[SUP.1.RL.3]** If quality assurance of work products (BP3) is rated N or P, then PA 1.1 shall not be rated higher than L. 

## **3.23.2.4 Assure quality of process activities** 

Quality assurance of process activities aims to discover nonconformances in process performance. This may include process assessments, audits, checks of correct application of methods and tools, and the adherence to defined processes, reports and lessons learned that will improve processes for future process performance. 

## **Rating rules:** 

**[SUP.1.RL.4]** If quality assurance of process activities is based on performing process assessments (either by a customer or internally) only, the indicator BP4 shall be downrated. 

**[SUP.1.RL.5]** If quality assurance of process activities (BP4) is rated N or P, then PA 1.1 shall not be rated higher than L. 

## **3.23.2.5 Ensure resolution of non-conformances** 

Non-conformances identified in any kind of quality activities, such as reviews must be resolved. 

Often there is a lack of understanding that the initiator of the nonconformance alone cannot determine what exactly has to be improved. Therefore, joint coordination between initiator and resolver may be necessary in a timely manner. 

Non-conformances have a priority and a due date for resolution. The resolutions shall be agreed upon. 





Prevention of non-conformances ensures they will not occur systematically again. Various measures of technical, mathematical, or organizational nature can support process quality assurance for this purpose. Supporting techniques may be continuous monitoring, cross-functional collaboration, root cause analysis with 5-why, lessons learned, etc. 

## **Rating rules:** 

**[SUP.1.RL.6]** If non-conformances related to work products are neither identified nor documented, then BP3 shall be downrated. 

**[SUP.1.RL.7]** If non-conformances related to process activities are neither identified nor documented, then BP4 shall be downrated. 

## **3.23.2.6 Escalate non-conformances** 

Non-conformances that cannot be resolved by project staff or those that are delayed too much shall be escalated to an appropriate level of management. This is to cover all relevant stakeholders (e.g., technical and quality management, customer, suppliers). Escalations are resolved by means of corrective actions ensured by these stakeholders; note that not each and every non-conformance will be subject to escalation. 

Established criteria of urgency and impact can help identifying the appropriate level of management. A defined status model for escalations can help tracking the escalations to completion. 

The resolution of escalated non-conformances may be an indication for the effectiveness of escalation measures. 

## **Rating rules:** 

**[SUP.1.RL.8]** If escalations are not followed up on by effective corrective actions, then BP7 shall not be rated higher than P. 





# **3.24 SUP.8 Configuration Management** 

_The purpose is to establish and maintain the integrity of relevant configuration items and baselines and make them available to affected parties._ 

# **3.24.1 General information** 

Configuration management covers the identification of configuration items, namely relevant inputs and work products of relevant stakeholders of processes and the control of modifications. Furthermore, it covers the management of baselines for different disciplines, sites, processes, etc. 

Configuration management for different domains (such as hardware engineering, system or software development) may differ. Different approaches and “de facto” standard tools may be appropriate. Nevertheless, there should be an overall consistent baseline set available. 

Configuration management importance and complexity rises with the size of the organization, number of interfaces, and the number of work products that need to be maintained. The chosen configuration management approach must be suited to handle the given complexity adequately. 

# **3.24.2 Rating rules within the process** 

## **3.24.2.1 Identification of configuration items** 

As a starting point, all work products needed to produce the final product should be considered as configuration management items. Example: while requirements, design, test cases and results etc. may be identified configuration items, a meeting agenda or minutes may not be. This may also include input work products from external sources like externally-procured software libraries. Moreover, it is not an obligation to include development tools themselves as configuration items (though at least their version used should be documented) unless they may become a part of the product to be controlled. 





The further identification of configuration items needs to consider the organization, domains and respective stakeholders. As there can be several reasons to include or exclude configuration items, criteria shall be defined. Such criteria can be derived for example from formal requirements (e.g., in safety or security), policies, application parameters, categories such as documents, requirements, source code, deliveries etc. As configuration items identification can support quality assurance (SUP.1) and vice versa, quality-driven criteria may also be given or derived for it. 

For configuration management it is crucial to establish control of changes to the relevant product it is intended to support. Therefore, the selection criteria should be verifiable on the outcome of the configuration item identification. 

## **Rating rules:** 

**[SUP.8.RL.1]** If the configuration items identification fails to include stakeholder needs related to the product(s) to be controlled, the indicator BP1 shall not be rated higher than P. 

**[SUP.8.RL.2]** If the identification of configuration items does not sufficiently cover the relevant work products (BP1), and this results in relevant work products not being controlled, baselined and reported, the indicators BP4, BP5 and BP6, respectively, shall be downrated. 

## **3.24.2.2 Configuration management mechanisms** 

To support organizations for the availability of configuration items, the configuration management enables and supports the parallel working on configuration items. For each product domain, different configuration management practices and tools may be required to fit those needs. 

Configuration management mechanisms need to be adequate for the number and composition of configuration items to be managed. A rather small number of configuration items can be managed in a simplified form. 

Configuration items may have very different characteristics regarding the effort required for their creation, change and 





maintenance. For example, changes to hardware configuration items (e.g., schematics and layout for printed circuit boards) typically require higher effort and time, while software-related configuration items like configuration files can be changed faster. 

Performing the SUP.8 process should establish a “configuration management system.” However, that does not necessarily mean one single tool or repository for all configuration items. Configuration items may be stored in different repositories (e.g., hardware schematic drawings within their dedicated design tool, software code in a versioning environment, software design models as a CASE tool database element), thus indicating a need for an individual version control tool, for instance. 

However, the resulting complexity of a rising number of configuration items stored in multiple locations may not be adequate in every context. Distributed storage and handling still must follow the idea of an integrated “configuration management system” that supports its mechanisms, such as control, baselining, and reporting, across all subsystems. 

The software domain benefits from the usual lower effort and time needed to make changes to their configuration items but should benefit from parallel work as much as possible without conflicts. As this may result in a high complexity to be managed, different and additional practices may be necessary depending, for example, on the size of the development team and the resulting amount of actual parallel work performed. For instance, branching and merging is a practice to create different versions (branches) of a set of configuration items. This allows for making changes and then optionally merging them back or even forward to other configuration items. Branches can satisfy different purposes such as single release creation and maintenance, stabilization and troubleshooting of versions, or preparation of versions that can be supported for long time bug fixing only (frozen branch). Branching and merging guarantees valid statuses of configuration items and organizes parallel changes. 

Specifically for software source code, branching and merging often refers to a codebase. Here, branching and merging further supports 





software quality-related objectives (e.g., dependent on the level of release a branch is leading to, software metrics specific for various branches, different definitions of code test and review coverage). 

However, branching and merging generally relates to any configuration items, not only to the software source code level. 

## **Rating rules:** 

**[SUP.8.RL.3]** If there is no dedicated configuration management tool in place but the established procedure is adequate for the complexity of the product to be developed, then BP3 shall not be downrated. 

**[SUP.8.RL.4]** If the established mechanisms for configuration management cannot support the complexity related to the product, the indicator BP3 shall be downrated. 

## **3.24.2.3 Baselines** 

Configuration baselines are frozen (i.e., read-only) sets of configuration items at a specific point in time. They can act as reference point for future changes and support rollbacks when necessary. Baselines can be driven by purpose and time. 

Expectations for defining and establishing baselines are: 

- Internal and external baselines triggers are possible. For example, internal baselines can provide requirements and design information to testing and verification departments. An externally triggered baseline is, for example, necessary to fulfill SPL.2.BP8 for the release package delivered to the intended customer. 

- Baselines may be created to cover different sub-domains, disciplines, sites, processes etc., e.g., hardware vs software, design vs test work products. In this case, baselines should be organized hierarchically: if there is, e.g., a software baseline including all relevant software files and development documentation, and another one for hardware, then a higherlevel baseline needs to connect these two subdomain baselines 





(e.g., via a product bill-of-material). Furthermore, it is important to consider that these two subdomain baselines and the higherlevel baseline may use different configuration management subsystems. On the highest level an overall baseline should cover all required configuration items regardless of type, domain, etc. 

- The baselines contain complete and consistent sets of configuration items required to reproduce the progress achieved between the baselines. 

## **3.24.2.4 Completeness and consistency** 

Completeness and consistency of configuration items and baselines is important to ensure the overall quality and integrity. It requires an appropriate set of measures for ensuring their completeness and consistency. 

This can be supported by using traceability information, results of verifications, data of version control systems and change control systems for verifying that changes are properly documented. 

For example, dedicated configuration audits may verify the suitability of configuration items and integrity of the baselines for the respective domain, organization, and product. 

## **Rating rules:** 

**[SUP.8.RL.5]** If baselines for different disciplines or processes are not consistent, or if overall baselines do not exist, the indicator BP7 shall be downrated. 

**[SUP.8.RL.6]** If establishing baselines (BP5) is downrated, the indicator BP7 shall be downrated. 

**3.24.2.5 Verify backup and recovery mechanisms’ availability** 

Backups are an aspect of ensuring the availability and integrity of configuration items and baselines for all stakeholders. Factors that influence the availability and performance of backups are, for 





example, frequency of changes, storage location, their retention period, and the recovery process. 

Backup and recovery mechanisms are recognized as an important foundation of configuration management. This is often performed and maintained centrally by an IT organization, and as such often regarded as being outside of the scope of the configuration management personnel of a project. If backup and recovery is based on, or represented by, internal IT policies or strategical decisions (e.g., outsourced IT), then this may not be rated negatively. 

Backup and recovery mechanisms must not be confused with archiving. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0203-03.png)


<!-- Start of picture text -->
BP1 BP2 BP3 Define configuration item  Establish configuration Identify configuration items properties management according to according to BP4 BP5 Control modifications Establish baselines according to according to BP6 BP7 BP8 Summarize and Ensure completeness and  Verify backup and recovery communicate configuration consistency mechanisms availability status <!-- End of picture text -->





- **3.25 SUP.9 Problem Resolution Management** 

_The purpose is to ensure that problems are identified, recorded, analyzed, and their resolution is managed and controlled._ 

# **3.25.1 General Information** 

The Problem Resolution Management Process covers the management of all issues where, for example, more than one stakeholder is involved, or which are not resolved immediately. 

For instance, a customer may be the initiator of a problem report that is addressed by the development project. In some cases, there even is no direct interaction between the customer and the development project, where the interface is managed by a customer support organization, for example. Such levels of interfaces need to be considered. 

# **3.25.2 Rating rules within the process** 

## **3.25.2.1 Problem identification** 

The identification of problems includes the following aspects: 

- if applicable, project lifecycle phase in which problem is recorded (e.g., during prototype construction, series development 

- if applicable, initiating communication interfaces between project-specific disciplines, affected domains and subprojects (e.g., software platform, AI build, hardware sample) 

- supporting information required, e.g., for reproducibility, frequency of problem occurrence or observed effects and patterns. 

## **3.25.2.2 Determination of cause and impact** 

The expectations for an adequate cause and impact determination of problem records cover the following aspects: 





- the systematic evaluation of the root causes 

- the systematic evaluation of potential effects of the identified problems on other systems (e.g., use of standard software components across different projects) 

- the systematic consideration of common problems, and potential common causes, in the same application (e.g., re-use of erroneous code in software clones, variants) 

## **Rating rules:** 

**[SUP.9.RL.1]** If the identification and recording of problems (BP1) is rated P or N due to an imprecise description, then BP2 shall be downrated. 

## **3.25.2.3 Authorize urgent resolution action** 

When 

- the timeframe for resolving of a resolution is not suitable or too short, or 

- regular problem management and resolution is not possible short-term, 

then urgent resolution might be necessary. Urgent resolution requires special authorization. 

Examples are releasing ad-hoc instructions, product call-backs, or implementing a workaround. To prevent further damage and/or harm, urgent resolution actions may also include unconventional approaches, such as disabling certain functionalities or the entire systems. 

However, such short-term and workaround actions (i.e., divergent to the defined process) still need to be synchronized with permanent problem resolution (i.e., according to the defined process). Urgent resolution action is to avoid – or limit – harm but not serve an excuse for not following systematic problem resolution. 

## **Rating rules:** 





**[SUP.9.RL.2]** If rules for urgent problem resolution are defined, but urgent resolution has so far not been needed, then BP3 shall not be downrated. 

## **3.25.2.4 Alert notification** 

Preparing for an alert notification as a means for problem resolution involves communicating the problem to relevant customers and stakeholders, independent of the originator of the problem. 

This step identifies issues in connected or distributed projects, systems, and related variants. Proactive alert notification may be needed to inform their direct customers, receiving platforms or even authorities. 

Such notifications may be triggered based on criticality, type, or root cause of the problem. In highly-automated development environments, also problems rated as less critical/urgent may lead to the information of affected parties (e.g., by using common problem management tools). 

For all alert notifications to be effective, usable and suitable descriptions with clear and concise language are necessary, reflecting the recipient’s level of understanding. 

In the context of deciding on alert notifications, the precision and comprehensiveness of the problem description should be taken into account. 

## **3.25.2.5 Multi-dependencies and status tracking to closure** 

In the context of SUP.9, problems may be organized hierarchically, meaning a set of problems may be identified to be sub-problems of a more general problem. 

Furthermore, as SUP.9.BP5 says, a problem might be resolved by means of change requests and/or development tasks. Especially in presence of ALM and/or PLM tools, such development tasks and change requests can be represented by their own repository/database objects. This signifies change requests and development tasks are often directly linked to the problem. 





Thus, the status tracking of a problem needs to be consistent with the status of all consequent change requests and tasks, etc. The closure of a problem, in particular, will require the closure of its associated change requests and tasks. 

In Figure 3-3, problem A is resolved by means of a change request, which in turn is processed by means of development tasks 1 and 2. The status situation, however, is not consistent: a problem cannot be closed if its resolution actions are not closed first. Since, a problem can – but does not have to be resolved – via change requests, problem B in Figure 3-3 shows another inconsistent example. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0207-02.png)


_Figure 3-3: Examples of inconsistent status between problems and other associated work items_ 

Any problem can be tracked using the status information assigned to it. When the status of a problem is set to resolved, the problem solving shall be confirmed by the problem report initiator by early and objective evaluation if applicable (e.g., in system demos or inspection meetings) or shall be documented in a reproducible manner. 

## **Rating rules:** 

**[SUP.9.RL.3]** If the status of a problem is set to resolved while associated work items (such as change requests or development tasks etc.) are not yet completed, then SUP.9.BP6 shall be downrated. 






![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0208-00.png)


<!-- Start of picture text -->
according to BP1 BP2 BP3 Identify and record the  Determine the cause and the  Authorize urgent resolution problem impact of the problem action BP4 BP5 Raise alert modifications Initiate problem resolution BP6 BP7 Report the status of problem Track problems to closure resolution activities <!-- End of picture text -->





- **3.26 SUP.10 Change Request Management** 

_The purpose is to ensure that change requests are managed, tracked and implemented._ 

# **3.26.1 General information** 

The Change Request Management Process covers the management of all change requests. 

Change request management may be using the same workflow approach as Problem Resolution Management (SUP.9) or an independent, fully separated one. In both cases, the decision authority and interaction of their stakeholders is of high importance according to the organizational and/or project-specific aspects like affected disciplines (e.g., system, software, electronics), affected domains (e.g., platform, COTS-Software), internal and external stakeholders or affected sites. 

Change requests might be initiated by problems, which needs to be visible by means of a corresponding traceability and considered during tracking (see also subchapter 3.25.2.5). 

# **3.26.2 Rating rules within the process** 

## **3.26.2.1 Change request identification and recording** 

The identification and recording of change requests include the following aspects: 

- if applicable, project lifecycle phase in which change request is recorded and needed (e.g., during prototype construction, series development) 

- if applicable, initiating communication interfaces between project-specific disciplines, affected domains and subprojects (e.g., software platform, AI build, hardware sample) 

- supporting information required, such as alternatives and variable content for a change, references or demonstrators 





Traceability between change requests, problems, affected work products and corresponding baselines must be ensured over all affected disciplines and all affected domains considering the projectspecific complexity. 

## **3.26.2.2 Analysis and assessment of change requests** 

The expectations for an adequate analysis of change requests cover these aspects: 

- The input from all relevant stakeholders (internal and external) is considered including technical aspects and potential side effects, such as degraded functionality or compatibility problems. 

- Feasibility, risks, complexity and impact regarding the potential changes are systematically evaluated and documented. 

- Modification and potential alternatives are documented. 

- Acceptance criteria for confirming implementation are established (e.g., selection of existing regression test case(s), newly developed test case, review of all modified work products). 

- The change request is compliant with agreed regulations and policies. 

The analysis of change requests should be capable of identifying affected work products. The process performance indicator PA 1.1 of this process therefore should reflect the importance of the analysis result. 

## **Rating rules:** 

**[SUP.10.RL.1]** If the analysis omits addressing potential side effects, the indicator BP2 shall not be rated F. 

**[SUP.10.RL.2]** If the identification and recording of changes (BP1) is rated P or N due to insufficient content, then BP2 shall be downrated. 

## **3.26.2.3 Decision authority** 

Due to often more sensitive information like actual efforts, timelines, delegation, subcontracting or different stakeholders participating, the formation of a decision authority may become mandatory. 





This decision authority, which is for simplification considered as _change control board_ (CCB) is expected to cover these aspects: 

- All affected disciplines are appropriately represented. 

- All required stakeholders are represented (e.g., project manager, tester, customer sales manager, Product Owner). 

- The participants have the necessary authority to take decisions. 

- CCB takes decisions in time; delegates issues, if necessary. 

- • Agreement and approval in suitably timely manner, for supporting the alignment of changes with planned releases (see SPL.2 BP1). 

- Depending on the organizational/project structure and/or constraints (e.g., platform responsibility, budget, effort), there may be multiple CCB’s, such as hierarchical or organizational CCBs which may have to be represented as well. 

A decision authority depends on analysis results for its approval and can be expected to provide its share, but not to provide a verification or repetition of such analysis results. 

## **Rating rules:** 

**[SUP.10.RL.3]** If not all relevant disciplines or stakeholders are represented in the approval authority, the indicator BP3 shall not be rated F. 

**[SUP.10.RL.4]** If it is apparent that approval decisions are not taken or not taken in time without justification, the indicator BP3 shall be downrated. 

**[SUP.10.RL.5]** If the analysis of the change request (BP2) is rated P or N, the indicator BP3 shall not be rated higher. 

## **3.26.2.4 Parallelism and traceability of change requests** 

Change request management often creates parallel work activities, such as changes relating to other change requests, work products, problems, etc. This parallelism may be reflected in handling, linking of parallel or parent/child relationships of change requests to each other or even to tasks and problems. 





Said parallelism may quickly become complex, challenging the management of all related disciplines and processes throughout the different states or workflow of them until closure. 

Traceability of change requests should enable a structured handling of such a parallelism. The process performance indicator PA 1.1 of this process should reflect the importance of the traceability. 

## **Rating rules:** 

**[SUP.10.RL.6]** If the rating of establishing bidirectional traceability (BP4) is downrated due to missing dependencies between change requests and affected work products, the indicator BP2 shall be downrated. 

## **3.26.2.5 Confirmation of Implementation** 

When confirming change request after implementation the following aspects may need to be considered: 

- A review of the implemented change requests ensures that all relevant processes (e.g., SYS, SWE, MLE, MAN, and SUP) are applied and corresponding work products are updated accordingly. 

- Subsequent activities, actions and tasks are reflected, such as trainings, inspect and adapt meetings, reporting, etc. 

## **Rating rules:** 

**[SUP.10.RL.7]** If the confirmation of implemented changes misses that relevant processes are not applied, the indicator BP5 shall be downrated. 

**[SUP.10.RL.8]** If the confirmation of an implemented change request is not including agreed acceptance criteria or policies, the indicator BP5 shall be downrated. 

**[SUP.10.RL.9]** If the analysis of change requests (BP2) is rated P or N due to missing information regarding their 





implementation confirmation, the indicator BP5 shall be downrated. 

## **3.26.2.6 Track change requests to closure** 

Any change request action is to be tracked to closure of which there may be more than one final state. Final closure may depend on feedback from the initiator of the change itself, which should therefore be sought in early and objective evaluation, for example, in system demos or inspection meetings. 

## **Rating rules:** 

**[SUP.10.RL.10]** If the initiator of the change request is not sufficiently authorizing the closure of the change and this is substantial regarding the project, the indicator BP6 shall be downrated accordingly. 

**[SUP.10.RL.11]** If the initial recording of change requests (BP1) is rated P or N due to missing information about the initiator or reason, the indicator BP6 shall be downrated. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0213-06.png)






# **3.27 SUP.11 Machine Learning Data Management** 

_The purpose is to define and align ML data with ML data requirements, maintain the integrity and quality of all ML data, and to make them available to affected parties._ 

# **3.27.1 General information** 

Machine learning needs data for the training process of MLE.3 and the testing activities of MLE.4. To ensure success of the training process, data of a controlled quality are required which are aligned with the ML data requirements of MLE.1. 

Because of cost and effort, ML data are often not only collected and categorized for usage in a single project. Instead, data collection and categorization might be performed continuously by a dedicated organizational entity. A project would then make use of the ML data pool provided by the organization. 

SUP.11 Machine Learning Data Management is related only to the data management activities which are required by the MLE process group of the assessed project. 

# **3.27.2 Rating rules within the process** 

## **3.27.2.1 Establish an ML data management system** 

The management of ML data requires an ML data management system which includes a suited lifecycle management to mark the status of a data item. This system could be in simple cases reduced to a storage system and metadata maintained on the data itself, provided the file type supports metadata. 

The assessor needs to judge the suitability of this ML data management system based on the ML data requirements and the amount of data collected for the ML training and test. 

For the rating, the assessor needs to understand especially the interfaces to provide and categorize data. 





For example, object detection in video might require a way to label video sequences by company external workers for supervised training. Reinforcement learning might require an interactive approach (e.g., question answering) to judge the correctness of output created by the model, which in this case could be part of SUP.11, depending on the setup, even if the judgement is part of the MLE.3 Machine Learning Training process. In both cases, the ML data management system must generally provide an opportunity to import all data and store it. 

**Rating rules:** 

**[SUP.11.RL.1]** If required ML data management activities are not supported by the ML data management system, then SUP.11.BP1 shall be downrated. 

## **3.27.2.2 Develop an ML data quality approach** 

ML data with known quality is an important factor for the success of the MLE group. This requires an approach which defines the ML data quality criteria to be met and how to check that the ML data satisfies the ML data quality criteria. One important aspect of ML data quality criteria is the avoidance of biased data. Biases to avoid may include sampling bias (e.g., gender, age) and feedback loop bias. 

Usually, the amount of data required for the ML training and test is so high, that the analysis of the quality of the ML data uses statistical methods. 

ML data quality criteria shall be defined before data is used for the ML processing/training. Examples of ML data quality criteria are relevant data sources, reliability and consistency of labeling, completeness against ML data requirements. 





# **3.28 MAN.3 Project Management** 

_The purpose is to identify and control the activities and establish resources necessary for a project to develop a product in the context of the project’s requirements and constraints._ 

# **3.28.1 General information** 

The purpose of the process Project Management is to cover all aspects of planning, monitoring and tracking. 

In Automotive SPICE<sup>®</sup> 4.0, all planning activities are covered in MAN.3 Project Management and PA 2.1 Process Performance Management process attribute of the respective processes. 

Release planning and the management of release baselines represent the determining of functional content to be implemented and are addressed in SPL.2 Product Release and SUP.8 Configuration Management. 

**3.28.1.1 Changed concept in Automotive SPICE**<sup>**®**</sup> **4.0 (define and monitor)** 

The formulation “define and monitor” is used for the base practices BP4 (work packages), BP5 (estimates and resources), BP6 (skill, knowledge and experience), BP7 (interfaces and commitments), and BP8 (schedule). 

The term “define” addresses the setup of artifacts or documented information where the term “monitor” covers the continued reevaluation of artifacts and documented information. 

To ensure consistency, adjustment is done based on issues found in monitoring of all the aforementioned aspects. Consistency here means that all planning aspects demonstrate feasibility of the project. 





# **3.28.2 Rating rules within the process** 

## **3.28.2.1 Scope of work** 

The scope of work must cover the motivation (goals), the boundaries including project and product scope, and the constraints of the project. Describing only the product to be developed is not sufficient. 

**Rating rules:** 

**[MAN.3.RL.1]** If the scope of work (BP1) is a product description only, the indicator BP1 shall not be rated higher than L. 

**[MAN.3.RL.2]** If the scope of work (BP1) is not appropriately documented and updated during the project lifecycle, the indicator BP9 shall not be rated higher than L. 

**[MAN.3.RL.3]** If the required content of the scope of work (BP1) is distributed over several work products, the indicator BP1 shall not be downrated. 

## **3.28.2.2 Defining project planning artifacts** 

Based on the scope of work, the project lifecycle (BP2) is defined according to the size, complexity and the context of the project. The lifecycle defines major milestones of the project like project start, sample deliveries or start of production, and it defines the development phases. The lifecycle may be standardized on organizational level and adapted to project specific conditions or developed solely for one particular product development. 

It is not always recommendable to set up a detailed work package planning for the entire project lifecycle, since there are many changes to the scope of work during the conduct of a project. Therefore, as a rule of thumb, an appropriate detailed planning of work packages encompasses the next two releases. 

New concept: IIC – work package (instead of work breakdown structure) work packages can also be: 

- tickets in a tracking system 





- entries in a planning tool 

- cards on a Kanban board 

Dependencies of work packages have to be documented in the work package definition. Usually this includes a precondition that must be present before starting the work package and/or a certain output that serves as precondition for another work package. 

Dependencies become critical when they include a certain risk of missing project milestones. 

The planned effort for work packages shall be determined based on a reproducible estimation. 

Not acceptable examples are a simple “best guess” by project manager or estimates by a single person only without any further review or without involvement of affected parties. 

Another aspect that must be considered is an adequate size for the work packages. The size of the work packages should not exceed the time of one – max. two – monitoring cycles to ensure proper monitoring of the work packages. As an alternative, the monitoring of work packages refers to defined status information to evaluate the degree of completion. 

The necessary resources should include, for example, people, development tools, hardware samples, infrastructure and test equipment. 

Skills are specific characteristics of people like the ability to communicate, to learn new things, leadership, etc. Knowledge includes also process, project and product specific training. Experience is a result of long-term practicing certain activities. Interfaces (BP7) of the project can be 

- a development partner, such as 

   - other development parties contracted by customer, working on the same system, 

   - other development parties contracted by the assessed organization, working on the same system (see ACQ.4), 

   - the customer, working on the same system, 





- internal departments (sales, purchasing, quality management etc.), 

- service providers (for, e.g., infrastructure, cloud services), 

- platform development, or 

- other development sites. 

For all the interfaces that have an impact on the results of the assessed project, the commitments have to be documented and monitored. In case of any deviation an escalation mechanism shall be effective. 

## **Rating rules:** 

**[MAN.3.RL.4]** If the dependencies between work packages are not identified, the indicator BP4 shall not be rated higher than L. 

**[MAN.3.RL.5]** If any of the following: 

- start and end date 

- planned effort and actual effort 

- correction of effort or end date if work package is not completed on time 

is missing for work packages, the indicator BP4 shall not be rated higher than P. 

**[MAN.3.RL.6]** If the estimation approach used and the origin of the estimates are not reasonable, the indicator BP5 shall not be rated higher than P. 

**[MAN.3.RL.7]** If the size of work packages is larger than two monitoring cycles of the project and the progress of work packages cannot be measured, the indicator BP4 shall be downrated. 

**[MAN.3.RL.8]** If critical dependencies in the schedule are not determined, the indicator BP8 shall be downrated. 

**[MAN.3.RL.9]** If training for process, project and product specific topic is not provided to project participants, the indicator BP6 shall be downrated. 





**[MAN.3.RL.10]** If more than two development partners are involved and agreements and commitments are not documented and signed, the indicator BP7 shall be downrated. 

## **3.28.2.3 Monitoring** 

A proper monitoring cycle ensures a timely detection of deviations regarding work packages (BP4), estimates (BP5), skills, knowledge and experience (BP6), agreed interfaces and commitments (BP7), and schedule (BP8). As a rule of thumb, a weekly monitoring is in most the cases appropriate. In the context of the project a more frequent monitoring might be needed (e.g., when project is in task force mode). The monitoring of skills, knowledge and experience may be decoupled from the monitoring of the other planning aspects. 

Tracking of corrective actions may also be linked to SUP.9 Problem Resolution Management. 

## **Rating rules:** 

**[MAN.3.RL.11]** If the monitoring cycle is not appropriate to detect deviations of planned versus actual planning items, the respective indicators for monitoring (BP4, BP5, BP6, BP7, BP8) shall not be rated higher than P. 

## **3.28.2.4 Actual project progress** 

In practice a project manager cannot resolve all issues that arise during project monitoring. Resource issues are frequently decided by higher level management, while schedule deviations may be discussed with the customer. It is essential for the success of a project that mechanisms for communication and escalation with all involved stakeholders are effective. 

## **3.28.2.5 Release management** 

Releases and their management are not dealt with in a single process only but represent a topic distributed across several processes: 





- Generally, the project must define which information, work products, and products have to be delivered to or received from all relevant stakeholders (MAN.3.BP7). 

- The planning of releases is based on the work packages (BP4), and the schedule (BP8) in MAN.3 and on the release plan in SPL.2 Product Release. 

- The release must be built from configured items (SPL.2.BP4) which relates to configuration management that ensures integrity (SUP.8). Deadline information of product releases will be part of schedules (MAN.3.BP8). 

- Release planning is also covered in the requirements processes (SYS.2.BP2, SWE.1.BP2, HWE.1.BP2 and MLE.1.BP2) which expect a mapping of requirements to specific releases (see Note of those BPs). 

## **Rating rules:** 

**[MAN.3.RL.12]** If product release deadlines or milestones are not consistent with the release scope, the indicators BP8 and BP9 shall be downrated. 

**[MAN.3.RL.13]** If for the current and next release the expected activities are defined and monitored completely, the indicators BP4 and BP8 shall not be downrated. 

**[MAN.3.RL.14]** If links between different types of planning information are not supported by tools, this shall not be used to downrate the indicator BP9. 

## **3.28.2.6 Consistency of planning information** 

For the rating of the project management process, it is important that the definition and monitoring of project attributes like work packages, estimates and resources, project interfaces and dependencies will be evaluated individually. 

All these attributes have strong dependencies that require to maintain consistency between them. Therefore, the adjustment of project management work products is combined into one Base Practice to ensure consistency. 





Activities of the master project and subprojects have to be aligned and consistent, such as project plans for the different engineering domains. Dependencies between these plans must be easily identified and mapped. Adjustments to activities have to be considered in all relevant planning artifacts. 

For project management, explicit links between plans and schedules, for example, are not required. Consistency can be reached by comparing planned versus actual and if needed adjusting planning information. 

## **Rating rules:** 

**[MAN.3.RL.15]** If planning information of sub-projects is not consistent with the overall planning, the indicator BP9 shall be downrated. 

**3.28.2.7 Estimation of change requests and problem resolution** 

During an automotive development, change requests, risk treatment activities, problems, quality issues and defect removals can be anticipated. This needs to be reflected in the project planning information. 

## **Rating rules:** 

**[MAN.3.RL.16]** If the definition of work packages, effort and resources, and the definition of schedule(s) do not sufficiently reflect change requests, risk treatment activities, problems, quality issues and defect removals, the indicators BP2, BP8 and BP5 shall be downrated. 

# **3.28.3 Rating rules with other processes** 

## **Rating rules:** 

**[MAN.3.RL.17]** If the definition of risk treatment activities (MAN.5.BP5) is downrated due to incomplete definition of risk treatment activities, then the indicator BP4 shall be downrated. 

**[MAN.3.RL.18]** If the definition of Risk treatment activities (MAN.5.BP5) is downrated due to insufficient identification of 





required project resources for risk treatment activities, then the indicator BP5 shall not be rated higher than L. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0223-01.png)


<!-- Start of picture text -->
SYS.2 BP.3 HWE.1 BP.3 Analyze system  Analyze hardware requirements requirements related to BP.3 related to Evaluate feasibility of the project SWE.1 BP.3 MLE.1 BP.3 related to related to Analyze software Analyze ML requirements requirements <!-- End of picture text -->

**[MAN.3.RL.19]** If one of the related BPs in the requirement processes for system (SYS.2.BP3), hardware (HWE.1.BP3), software (SWE.1.BP3) or machine learning (MLE.1.BP3) is downrated due to a missing or incomplete analysis regarding technical feasibility, the indicator BP3 shall be downrated. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0223-03.png)


<!-- Start of picture text -->
SUP.9 BP.7 SUP.9 BP.6 Report the status of problem Track problems to closure resolution activities related to related to BP.10 BP.4 Review and report progress  Define and monitor work of the project packages related to related to SUP.8 BP.6 SUP.10 BP.6 Summarze and communicate  Track change requests to configuration status closure <!-- End of picture text -->

**[MAN.3.RL.20]** If one of the related BPs regarding status of configuration items (SUP.8.BP6) or regarding the status of problems (SUP.9.BP7) is downrated due to a missing or incomplete report, the indicator BP10 shall be downrated. 





**[MAN.3.RL.21]** If one of the related BPs regarding tracking of problems (SUP.9.BP6) or regarding tracking of change requests (SUP.10.BP6) is downrated due to a missing or incomplete status tracking, the indicator BP4 shall be downrated. 

# **3.29 MAN.5 Risk Management** 

_The purpose is to regularly identify, analyze, treat and monitor_ _<u>process related and product-related risks.</u>_ 

# **3.29.1 General information** 

Development projects must deal with events or incidents that potentially have a negative impact on achieving the project goals, like in terms of schedule, cost, quality, and functional content. In Automotive SPICE<sup>®</sup> , such events and incidents are called “undesirable events.” 

To perform effective risk management for the development project, determining the risk management scope is required. This includes potential incidents that can occur during the project lifecycle regarding the activities performed under responsibility of the project, or regarding relevant work products or regarding resources of the project. The risk scope is strongly dependent on the context of the project. 

# **3.29.2 Rating rules within the process** 

## **3.29.2.1 Sources of risks** 

Risk management should consider at least process-related and product-related undesirable events for which the risk has to be evaluated. 

Examples for process-related undesirable events are: 

- schedule deviations 

- project progress not according to the plan 

- unavailability of resources, including human resources 

- commitments from development partners not fulfilled. 





Examples for product-related undesirable events are: 

- defects delivered to customer 

- chosen platform is unsuitable for customer application 

- missing requirements 

- impact of changes to system behavior 

## **Rating rules:** 

**[MAN.5.RL.1]** If risk management does not consider process-related undesirable events, the indicator BP1 shall be downrated. 

**[MAN.5.RL.2]** If risk management does not consider product-related undesirable events, the indicator BP1 shall be downrated. 

**[MAN.5.RL.3]** If undesirable events and sources of risks are not updated on a regular basis, the indicators BP1 shall not be rated higher than P. 

**[MAN.5.RL.4]** If risks are not monitored and updated regularly, the indicator BP6 shall be downrated. 

## **3.29.2.2 Identify potential undesirable events and determine risks** 

For risk identification, knowledge of – and experience with – the product, its operating environment and the project must be available. Also, reuse of components from former projects may involve product-related risks. 

To evaluate the risk (of an undesirable event) all possible influencing effects must be considered. The risk is characterized by probability of occurrence and the severity of impact that is related to potential undesirable events. The characterization supports the prioritization of risks and their mitigations. Usually, probability and severity are rated according to a discrete scale (e.g., “high,” “medium,” “low”) that is easy to understand and to reproduce. These ratings are then combined to represent a risk value. 





## **Rating rules:** 

**[MAN.5.RL.5]** If aspects of reused development results are not considered in the identification of undesirable events, BP2 shall be downrated. 

**[MAN.5.RL.6]** If severity of impact and probability of occurrence of undesirable events are not evaluated in a reproducible way, the indicator BP3 shall be downrated. 

## **3.29.2.3 Risk treatment** 

The risk value is the basis for prioritization of the risks and for the application of risk treatment. For potential incidents with low risk value, risk treatment can be limited to monitoring of the risk. 

Concepts for risk treatment may include: 

- experiences from problem resolution to avoid re-occurrence 

- experiences from previous projects 

- accepting the risk 

- transferring the risk 

- countermeasures to reduce the impact or the probability of the risk 

When risk mitigation failed and the incident occurs, the problem resolution process is typically applied to solve the problem. 

## **Rating rules:** 

**[MAN.5.RL.7]** If the definition of risk treatment activities is not suitable to evaluate the progress and effectiveness of risk treatment activities, then BP5 shall not be rated higher than P. 

## **3.29.2.4 Monitor risks** 

Risk monitoring has to be performed regularly in relation to the project milestones and the release plan. 





## **Rating rules:** 

**[MAN.5.RL.8]** If monitoring of risk and progress of the mitigation activities is not performed regularly (e.g., synchronized with project monitoring cycle), then BP6 shall not be rated higher than L. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0227-02.png)


<!-- Start of picture text -->
BP1 Identify sources of risks BP2 BP7 Identify potential Take corrective action undesireble events BP3 BP6 Determine risks Monitor risks BP4 BP5 Define risk treatment  Define and perform risk options treatment activities according to <!-- End of picture text -->

**[MAN.5.RL.9]** If BP4 is downrated due to missing risk treatment options, the indicator BP5 shall be downrated. 

# **3.29.3 Rating rules with other processes** 

None. 





# **3.30 MAN.6 Measurement** 

_The purpose is to collect and analyze data relating to the work products developed and processes implemented within the organization and its projects, to support effective management of the processes._ 

# **3.30.1 General information** 

As MAN.6 Measurement was not included in the former VDA scope the experience regarding typical pitfalls in applying this process in an assessment is very limited. Therefore, in this guideline the number of rating rules for this process is rather low. 

# **3.30.2 Rating rules within the process** 

## **3.30.2.1 Key metrics** 

To understand the behavior of processes, their characteristics and limitations it is necessary to measure certain key metrics. These metrics shall reflect information needs of the management. Examples of information that may be used in process related metrics are: 

- lead time 

- resource consumption 

- review coverage and verification coverage vs. defects. 

For each metric, the following must be documented: 

- the formula (if applicable), 

- input data, 

- frequency of reporting, and 

- the control limits or threshold values. 

## **Rating rules:** 

**[MAN.6.RL.1]** If the metric specification is completely documented in terms of the topics listed above, BP2 shall not be downrated. 





## **3.30.2.2 Information needs** 

The information needs should be aligned with the stakeholders and decision-makers. 

For decision-making, a review of the analysis and interpretation of the collected metric is needed. 

**Rating rules:** 

**[MAN.6.RL.2]** If BP1 is downrated because there is no involvement of the decision-makers, the indicators BP5 and BP6 shall be downrated. 

**[MAN.6.RL.3]** If the analysis and the interpretation of the metrics are not reviewed before decision-making, BP4 and BP6 shall be downrated. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0229-06.png)


<!-- Start of picture text -->
BP1 BP2 Identify information needs Specify metrics according to BP3 related to Collect and store metrics BP5 Communicate measurement information BP6 BP4 Use metrics for decision Analyze collected metrics making <!-- End of picture text -->

# **3.30.3 Rating rules with other processes** 

None. 





# **3.31 PIM.3 Process Improvement** 

_The purpose is to continually improve the organization’s effectiveness and efficiency through the processes used and ensure alignment of the processes with the business needs._ 

# **3.31.1 General information** 

As PIM.3 Process Improvement was not included in the former VDA scope the experience regarding typical pitfalls in applying this process in an assessment is very limited. Therefore, in this guideline the number of rating rules for this process is rather low. 

# **3.31.2 Rating rules within the process** 

## **3.31.2.1 Process improvement application** 

Process improvement is established in the automotive industries and known, for instance, as “lessons learned processes” or “continuous improvement.” In the context of Automotive SPICE<sup>®</sup> , it is important to act in a structured way. 

The process improvement process is applicable, for example, to: 

- achieving a target capability profile 

- realizing internal process optimization 

- removing particular weaknesses in process performance 

- conducting activities to achieve target performance determined from MAN.6 Measurement 

## **3.31.2.2 Improvement goals** 

A clear improvement goal shall be committed and defined. Improvement goals shall be communicated within the organization. 

## **Rating rules:** 

**[PIM.3.RL.1]** If there is no commitment regarding the improvements, BP1 shall not be rated higher than P. 

**[PIM.3.RL.2]** The rating of BP5 shall be in line to the rating of BP2. 






![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0231-00.png)


<!-- Start of picture text -->
BP6 SUP.1 Quality Assurance consistent with BP.1 BP.2 Identify improvement Establish commitment measures according to BP.3 BP.4 Establish process Prioritize improvements improvement goals BP.8 BP.5 Communicate results of  Plan process improvement improvement measures BP.7 BP.6 Confirm process  Implement process improvement improvement measures <!-- End of picture text -->

## **3.31.3 Rating rules with other processes** 

### **Rating rules:** 

**[PIM.3.RL.3]** If the identification of process improvement measures does not consider aspects of improvements identified in SUP.1.BP6, PIM.3.BP2 shall be downrated. 





## **3.32 REU.2 Reuse of Products** 

_The purpose is to ensure that reused (work) products are analyzed, verified, and approved for their target context._ 

## **3.32.1 General information** 

The reuse of components in the automotive business is a common method to establish sustainable development and to save effort and time in development. It is important to reflect this aspect according to the context of a project. 

Products for reuse can range from vehicle system components to software units. The process REU.2 is focused on the usage of previously developed products. 

Common approaches for reuse are, for example: 

- use of platform components (e.g., one ECU for multiple applications) 

- use of standard components (e.g., operating system) 

- use of legacy software components 

- use of FOSS 

- use of commercial off-the-shelf components (e.g., CAN driver) 

- use of configurable components (e.g., park distance control with 8, 12 or 16 channels) 

For a reused work product, it must be confirmed that it fits to the intended use of the target system. 

For further aspects of reuse of components, please also refer to 2.5.3 . 

### **3.32.1.1 Analysis of reused products** 

The analysis of reused products shall respect the current functional and non-functional requirements, environment, and stakeholder expectations. 

As result of the analysis, constraints and needed qualification for the product shall be defined. 





### **3.32.1.2 Ensure qualification of products for reuse** 

Until the qualifying is finished, reused products must be evaluated to determine if they are relevant for the risk management scope. 

## **3.32.2 Rating rules within the process** 

### **Rating rules:** 

**[REU.2.RL.1]** If the analysis of the reuse capability of the product does not consider constraints of the target architecture, BP2 shall not be rated higher than P. 

**[REU.2.RL.2]** If the constraints and defined qualification for the reused product is not based on the analysis (BP2), then BP3 and BP4 shall be downrated. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0233-06.png)


<!-- Start of picture text -->
BP1 MAN.5 Risk management consistent with BP1 BP2 Analyze the reuse capability Select products for reuse of the products based on according to BP3 BP4 Define limitations for reuse Ensure qualification of products for reuse BP6 BP5 Communicate information about effectiveness of reuse  Provide products for reuse activities <!-- End of picture text -->

## **3.32.3 Rating rules with other processes** 

### **Rating rules:** 

**[REU.2.RL.3** ] If MAN.5.BP1 is downrated due to not considering reuse products in defining risk sources, then REU.2.BP4 shall be downrated. 





