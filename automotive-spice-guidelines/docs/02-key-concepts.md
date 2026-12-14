# **2 Key Concepts and Overall Guidelines** 

## **2.1 No production or construction processes** 

This PRM/PAM does not define a process or assessment indicators for production processes. To avoid redundancies and potential inconsistencies with other international standards having production in scope such as IATF 16949 or VDA 6.3, PRM and PAM counterparts of production processes are not included at all. 

Correspondingly, there is no process for prototype and sample construction/workshops either. 

For these reasons, “process interfaces” to the production domain are required. In the hardware processes this is achieved by means of 

- output information items characteristics for HWE.2: 

   - 03-54 Hardware Production Data including `o` 14-54 Hardware bill of material `o` 04-55 Hardware layout 

   - 17-57 Special Characteristics, and 

- the “Ensure use of compliant samples” BP, including comprehensive notes, for HWE.3 and HWE.4. 

## **2.2 No procurement process** 

No procurement is introduced in this PRM/PAM for the following reasons: 

- Hardware development is requirements-driven, too. Therefore, what matters is compliance to the requirements for the respective environment, irrespective of the source from which HW or mechanical parts are obtained. Verification (HWE.3, HWE.4, SYS.4, SYS.5) will demonstrate that the physical product or sample is compliant with the design and with the requirements, respectively. 

- There are other standards related to procurement such as IATF 16949. 





A “process interface” to procurement can be considered existent by means of BP “Develop hardware detailed design” in HWE.2, together with Note 3. 

## **2.3 Specific terms used in base practices** 

Processes in Automotive SPICE<sup>®</sup> are passed several times within the project lifecycle. This iterative work concept is considered in the description of the processes (except: ACQ.2; Automotive SPICE<sup>®</sup> for Cybersecurity). 

Consequently, there is no hierarchical or temporal dependency for base practices and processes. The base practices do not imply a certain sequence, hierarchical order or pattern. They are primarily listed in a logical order. 

Therefore, also continued re-evaluation of work products and work packages is necessary in certain processes (e.g., MAN.5, MAN.3). 

## **2.3.1 Technical scope of the HWE processes** 

The technical scope of the HWE processes is electrical or electronic hardware engineering. This excludes 

- system level engineering, i.e., neither the mechatronic nor the ECU level (see also the definition of the term “hardware” in the glossary), 

- procurement (see subchapter 2.2), 

- mechanical or hardware sample manufacturing (see subchapter 2.1), and 

- production processes (see clause, subchapter 2.1). 

However, process interfaces are included to 

- procurement in terms of receiving physical design-compliant hardware parts, 

- production and prototype/sample workshops in terms of providing information such as production data and requirements, and receiving compliant samples, respectively. 





## **2.3.2 The scope of “system” in SYS.x** 

The scope of the SYS processes can be interpreted in a generic way, meaning they are not tied to a particular system boundary. This also signifies that the Automotive SPICE<sup>®</sup> PRM/PAM does not represent a product hierarchy. Rather, via different process instances the SYS.x processes may represent a “system of systems” or different levels of a single product, such as a mechatronic system or drive (motor plus ECU, or an ECU). 

The system boundary for: 

1. A **mechatronic system supplier** or **drive (i.e., motor plus ECU) supplier** would be the mechatronic product supplier. Both the mechatronic system boundary and the ECU system boundary would be reflected by separate process instances of the SYS processes in a decomposed manner. To the ECU system boundary within the mechatronic system the considerations in Figure 2-1 apply. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0049-04.png)


_Figure 2-1: Possible use of process instances to represent a mechatronic product composition_ 





2. A **control device supplier** would be the ECU supplier. This system boundary can also be reflected by the SYS processes because it typically comprises hardware, software, housing, connectors, etc. In consistency with the scope of this document, the HWE processes should then be used to reflect development of the fully assembled PCB. In this respect, the definitions of “hardware part” and “hardware component” in this document apply. See also Figure 2-1. 

3. A **semiconductor supplier** would be, e.g., a microcontroller or a system-on-chip supplier. This system boundary should be reflected in the Automotive SPICE<sup>®</sup> SYS processes because besides hardware it typically comprises a mechanical housing, firmware, etc. The HWE processes should then be used to reflect the hardware-related parts of this system. Note that in this context, the definition of “hardware part” and “hardware component” can represent ISO/IEC 26262’s notions of “hardware subpart” and “hardware elementary subpart.” See also Figure 2-2. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0050-02.png)


_Figure 2-2: Possible use of process instances to represent a microcontroller or system-on-chip_ 





## 4. A “ **software system.** ” 

A further scenario is a coherent software comprising different pieces of software, each running on a different node and/or target. Sometimes, only the overall software behavior is in focus; hence, the nodes and targets being considered transparent. Some people refer to this as a “software system.” 

A seemingly obvious approach could be not to address such a “software system” via SYS.x in favor of SWE.x, as it is about software. Indeed: 

- Overall software black-box behavior could be addressed via SWE.1. 

- Logical and technical software interfaces between the different pieces of software in such a “software system” could be addressed via SWE.2.BP1; the technical interfaces behind memory-mapped IOs or microcontroller registers such as cables, connectors, or bus connections in between would not need to be considered in SWE.2. 

- Logical interactions could be addressed as SWE.2.BP1. 

- The “interior” of each piece of software could be addressed via SWE.3 and SWE.4. 

However, this view causes problems when it comes to SWE.5. The software requirements will (as demanded by SWE.1.BP1) include non-functional expectations like response times or processing time limits. This indeed serves as meaningful input for software integration verification. However, such timing requirements cannot be achieved and verified without considering the nodes and targets as these also will consume time budgets. Depending on the technical realization, these time budgets could even differ. Similar issues arise when discussing SWE.6. 





## Further example: 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0052-01.png)


_Figure 2-3: Example architecture_ 

Consider the software-controlled synchronous blinking of hazard warning lights (Figure 2-3). This cannot be viewed as a sole “software system” while neglecting the hardware targets: during busoff the different pieces of software cannot communicate. Therefore, they must have established a common pulse scheme beforehand as otherwise during bus-off the synchronous flashing cannot be consistently maintained. The hardware, however, is subject to tolerances, and tolerances can change over time (e.g., because of thermal influence), potentially resulting in asynchronous flashing. 

Therefore, the notion of “software system” still requires using the SYS.x level as network nodes and hardware targets are, in fact, relevant. The SWE.x processes alone do not appear appropriate to address such scenarios. 

# **2.3.3 Requirements process oriented concepts** 

- **2.3.3.1 Characteristics of requirements in SYS.2, SWE.1, HWE.1** 

The original motivation of having an extra Verification Criteria BP in Automotive SPICE<sup>®</sup> was that, according to the requirements engineering state-of-the-art, a requirement shall be documented in a 





verifiable way, otherwise it does not represent a requirement. The former extra Verification Criteria BP was supposed to emphasize that. However, this has introduced PAM misunderstandings: 

1. Consider ratings such as: 

- BP1 “Specify Reqs” = F 

- BP4 “Ver Criteria” = N or P 

It is difficult to argue how requirements as a whole (BP1), which have _not_ been formulated in a verifiable way (BP4 = N/P), can be rated as F. Further, non-verifiable requirements even put in question how the entire process purpose can be regarded as being fulfilled. 

2. The distinct verification criteria BP appears to suggest that isolated information documented separately from requirements would be necessary. However, verification criteria are inherent in a requirements statement: 

Example 1: 

#1   “The ECU shall be able _to process at least 5 speed update bus messages within 1 [s] with a tolerance of +0.2[s]”_ 

Example 2: 

- #1a   “The ECU shall be able to _process vehicle speed update bus messages_ ” 

#1b   “When receiving vehicle speed update bus messages, the ECU shall be able _to process the bus message within 1 [s] with a tolerance of +0.2[s]”_ 

(The texts in italics are an example of information needed to make the requirement verifiable) 

3. The Automotive SPICE<sup>®</sup> Guidelines v1.0, clause 2.1.3, suggested that: 





- “ _There_ **_may_** _be ‘explicit additional verification criteria’ on top of what a requirement already says, … such as ‘Identification of a verification method or verification step (e.g., software test, system test) is necessary, ... special test methods, environments, …”_ 

The word “may” makes it clear that this is optional for requirements processes, namely, not mandatory. Absence of such information therefore cannot be used for downrating. 

Furthermore, the rules for SWE.6.BP1 and SYS.5.BP1 in the VDA Automotive SPICE<sup>®</sup> Guidelines v1.0 expected the same information as quoted above in italics. Consequently, downrating this would mean “double punishment” for both the requirements and the testing process, which is not considered compliant with ISO/IEC 33004’s notion of disjoint processes in a PRM. 

Furthermore, “preconditions,” “verification methods,” and “verification environment” are testing or verification concerns, respectively, but not requirements concepts (“Separation of Concerns” principle) which are now correctly, and exclusively, addressed in SYS.4, SYS.5, SWE.4, SWE.5, SWE.6, HWE.3, and HWE.4. 

4. Verifiability is only one out of many state-of-the-art requirements characteristics. Others are according to ISO/IEC IEEE 24765 _[ISO24765]_ , ISO IEEE 29148 _[ISO29148]_ , ISO 26262, INCOSE Guide for Writing Requirements _[INCOSE]_ , IREB CPRE _[IREB CPRE]_ , e.g., 

   - design-free/implementation-free 

   - unambiguous/comprehensible 

   - consistent, not contradicting any other requirement 

   - complete 

   - no redundancy across requirements 

   - atomic/singular 

To resolve all these misinterpretations, the new BP1 in SYS.2, SWE.1, and HWE.1 was introduced, which integrates the notion of verification criteria. 





Note that the decision of requiring characteristics for requirements at capability level 1 is not in conflict, or semantically overlapping, with GP 2.2.1. As pointed out in [Metz2016], GP 2.2.1 of SYS.2 may address different quality criteria such as structural requirements (e.g., by means of templates) or checklists. 

## **2.3.3.2 “Functional requirement” and “non-functional requirement”** 

There are no clear internationally agreed definition of the terms “functional requirement” and “non-functional requirement” (see discussion of references below). However, Automotive SPICE<sup>®</sup> still uses the two terms “functional requirement” and “non-functional requirement” in requirements-oriented processes to 

- make practitioners not forget about the importance of equally reflecting on ‘non-functional’ characteristics 

- enable assessors to downrate the absence of such information in requirements. 

**ISO/IEC IEEE 29148** _[ISO29148]_ defines in clause 5.2.8.3: 

- _“Functional/Performance… describe the system or system element functions or tasks to be performed by the system …”_ 

- _“Quality (Non-Functional) Requirements – Include a number of the ‘ilities’ in requirements to include, for example, transportability, survivability, flexibility, portability, reusability, reliability, maintainability and security.”_ 

The **IREB CPRE** _[IREB CPRE]_ says that: 

- _“Non-functional requirements” is an umbrella term and, thus, represents “quality requirements” or “constraints”._ 

- _Quality requirements are said to be, for instance, performance, reliability, usability, portability._ 

In **ISO/IEC IEEE 24765** _[ISO24765]_ the following can be found: 

- There are two definitions for “functional requirement:” 





      _1. “A statement that identifies what a product or process must accomplish to produce required behavior and/or results_ .” 

      _2. “A requirement that specifies a function that a system or system component must be able to perform.”_ 

- The definition of ‘non-functional requirement’ is 

   - “ _a <software> requirement that describes not what the <software> will do but how the <software> will do it.”_ 

- Non-functional requirements are further claimed to be synonymous to “design constraints.” 

The systems engineering **INCOSE Guide for Writing Requirements** _[INCOSE]_ informs: 

- _“Types of requirement – Requirements that address capability and function may be expressed in a different manner to constraints and requirements specifying other system properties (often confusingly called ‘non-functional’ requirements – a term that will not be used again in this guide). The guide is intended to cover the whole range of requirement types.”_ 

- **2.3.3.3 “Functional” and “non-functional” do not serve as requirement types** 

Base practice 2 of SYS.2, SWE.1, and HWE.2 require the structuring of requirements: 

_BP2: Structure system/software/hardware requirements_ **_._** _Structure and prioritize the system requirements._ 

_NOTE 3: Examples for structuring criteria can be grouping (e.g., by functionality) or product variants identification._ 

_NOTE 4: Prioritization can be done according to project or stakeholder needs (via, e.g., definition of release scopes). Refer to SPL.2._ 





In this context, the notions “functional” and “non-functional” are no relevant classification or categorization criteria for requirements. 

Reasons: 

- A particular requirement may, and on most cases will, contain both functional and non-functional information, and would therefore fall into both categories. See subchapter 2.3.3.1 for examples. 

- Differentiating would not have any implication on how requirements are further processed, i.e. there is no difference in needs for traceability, verification/validation, etc. 

# **2.3.4 Consistency and traceability** 

In the Automotive SPICE<sup>®</sup> consistency and traceability are addressed by a BP in the engineering processes and the change request management process. Furthermore, consistency is addressed in the project management process. 

## **2.3.4.1 Purpose of consistency and traceability** 

Traceability alone (e.g., the existence of links) does not necessarily mean that the information is consistent with each other. 

The information item 13-51 “Consistency Evidence” is explained as: 

- Demonstrating bidirectional traceability between artifacts or information in artifacts, throughout all phases of the lifecycle, by, e.g.: 

   - tool links 

   - hyperlinks 

   - editorial references 

   - naming conventions (i.e., “linked-by-name”) 

- Evidence that the content of the referenced or mapped information coheres semantically along the traceability chain, e.g., by: 

   - performing pair working or group work 

   - maintaining revision histories in documents indicating that corrections were made in regard to other documents’ content 





- providing change commenting (via, e.g., meta-information) of database or repository entries indicating that corrections were made with respect to other documents’ content 

Experience has shown that it appeared unclear how to ensure consistency without being able to trace the two respective pieces of information (in whatever form). Therefore, these two BPs have been reintegrated into one, which does not invalidate the additional advantages of traceability in subchapter 2.3.4.2. 

The following figure shows the relationships mentioned in the BPs respectively for traceability and consistency: 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0058-03.png)


_Figure 2-4: Consistency and traceability between system and software work products_ 






![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0059-00.png)


_Figure 2-5: Consistency and traceability between system and hardware work products_ 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0059-02.png)


<!-- Start of picture text -->
SW requirements SW architecture MLE.1 BP5 MLE.1 BP5 MLE.4 BP6 ML test approach MLE.4 BP6 ML test results ML requirements ML data requirements MLE.4 BP6 ML test data set MLE.2 BP6 ML architecture  MLE.3 BP4 bidirectional traceability validation data set  ML training and  Consistency and bidirectional traceability <!-- End of picture text -->

_Figure 2-6: Consistency and traceability between ML work products_ 

## **2.3.4.2 Other advantages of traceability** 

Traceability between or within work products of the same process is not addressed by the BPs at capability level 1. Instead, it may be considered in the context of GP 2.2.2 at capability level 2. 

In addition, bidirectional traceability further supports: 

- analysis of dependencies in both directions 





- determination of requirements coverage 

- determination of verification coverage 

- status tracking of implementation of requirements and verification measures 

- impact analysis and risk assessment of change requests on affected work products 

- impact analysis and risk assessment for changing technology 

- impact analysis on cost, schedule, effort, and technical impact 

**Rating Rules:** 

None. 

## **2.3.4.3 Granularity of traceability** 

The following list defines allowed levels of traceability granularity: 

- Requirements 

   - single requirement 

   - cluster of requirements 

- Architecture 

   - single software component 

   - cluster of software components 

- Software detailed design 

   - single software unit 

   - cluster of software units<sup>1</sup> 

- Hardware design 

   - single HW part 

   - single HW component (i.e., a functionally coherent cluster of HW parts) 

   - cluster of HW components 

- Verification/validation measures 

   - single verification/validation measure 

   - a cluster of verification/validation measures 

- Verification/validation results 

   - single verification/validation result 





   - cluster of verification/validation results 

- Single change request 

- Single problem record 

   - 1) More detailed explanation for traceability of clusters of SW design elements see subchapter on SWE.3, “Traceability and Consistency.” 

## **Rating rules:** 

**[TAC.RL.1]** If traceability is distinctly established between reasonable clusters of information instead of individual atomic elements, then the “Consistency and Traceability” BP shall not be downrated. 

## **2.3.4.4 Methodology/approach for traceability** 

A PAM does not predefine any methodology/approach or tools. The same applies for achieving traceability. The selected methodology/approach for traceability however need to be appropriate for handling the given complexity, such as by tool support. 

## **Rating rules:** 

**[TAC.RL.2]** If an automated tool-based approach for traceability is not used in favor of a manual approach with snapshot-based checks, then the “consistency and traceability” BP shall not be downrated. 

## **2.3.4.5 Evidence for consistency** 

The Automotive SPICE<sup>®</sup> PAM requires _ensuring_ consistency but not _reviewing_ or _documenting_ it. This means that the exact way this is done cannot be predefined. See also the information item 13-51 “Consistency evidence.” 

## **Rating rules:** 

**[TAC.RL.3]** If there is no explicitly documented review record or analysis record providing evidence of consistency between related 





information in favor of approaches such as performing pair working or group work, peer spot checks, explaining entries in revision histories in documents, or providing change commenting (via, e.g., meta-information) of database or repository entries, then the “Consistency and Traceability” BP shall not be downrated. 

# **2.3.5 “Communicate” base practice** 

At capability level 1 it is required that agreement and communication is effective. A PAM cannot predefine a particular form. Therefore, the information item 13-52 “Communication evidence” is explained as: 

- All forms of interpersonal communication, such as: 

   - emails, also automatically generated ones 

   - tool-supported workflows 

   - podcasts 

   - blogs 

   - videos 

   - forums 

   - live chats 

   - wikis 

   - meetings, orally or via meeting minutes (e.g., daily standups) 

Also, following both a push and pull principle can be acceptable. To evaluate if communication is effective, the assessor must consider the context of the project and the size and structure of the organization. 

## **Rating rules:** 

**[COM.RL.1]** If effective communication of agreed information at Capability Level 1 is not done based on baselines or by explicitly documented communication or review records, then BP “Communicate” shall not be downrated. 

Moreover, note that there is no full semantical overlapping with GP 2.1.6 at capability level 2. 





# **2.3.6 Verification process-oriented concepts** 

## **2.3.6.1 “Verification” instead of “testing”** 

The respective SYS, SWE, and HWE processes have been enhanced to address verification (being an umbrella term) instead of testing only. 

Reasons: 

- Especially at the system and hardware levels, testing is not the only verification approach. Rather, measurements (e.g., geometrical tolerances), calculations or analyses (e.g., strength/stress calculation using a finite element method), or simulations instead of using physical samples are other methods of verification. The same is true for mechanical or hardware development. Therefore, the umbrella term verification now forms the center of those processes’ purposes. 

- The process SWE.4 “Unit Verification” was already an exception as a software unit can be verified coherently by means of a combination of static analysis, testing, and code reviews (a view that is also inherent in ISO 26262-6:2018 clause 9). 

**2.3.6.2 No more use of term “item” in verification processes** 

Since Automotive SPICE<sup>®</sup> 4.0, use of the term “item” has been eliminated. 

The term “item” referring to an object-under-test conflicted with other standards like ISO 26262 “Functional safety for Road Vehicles” _[ISO26262]_ . This automotive domain-specific Functional Safety standard refers to an “item” rather as 

- a term representing a technical product or a distributed functionality from a logical-functional perspective, irrespective of how many systems will help implementing it (e.g., a new vehicle function such as adaptive cruise control, or a mechatronic vehicle-level system, such as an automatic side door access system); 





- the “thing” on which HARA is performed, in order to 

   - remove conflict with other standards, 

   - bridge the language of different standards, and 

   - enable a better alignment of Automotive SPICE<sup>®</sup> assessments and other types of assessments (e.g., ISO 26262 _[ISO26262]_ safety audits) in practice. 

- **2.3.7 No explicit notion of “specification” and “strategy” at level 1** 

Today, requirements or verification/validation measures are not necessarily contained in a physical single document but objects or entries in, for instance, 

- a database, or 

- repositories like application lifecycle management or product lifecycle management tools. 

These entries are usually allocated to releases and product variants, which is meta-information expressed via, for example, attributes. Furthermore, requirements and verification measures for a particular product may come from various sources, like standard product kits or platform documentation and new features for customers. Additionally, selective baselining is possible for sets of entries in such repositories. 

In this PAM this is emphasized by no longer talking about “specifications” in the respective processes but about “requirements” or “verification measures,” etc. This is further in line with ISO/IEC 330xx‘s new “information items” notion instead of “work product” indicators. 

In addition, this will prevent the assessor from downrating if such information is not represented in one physical document. 

Similarly, the former strategy BPs at capability level 1 have been removed in favor of reallocating their content to other existing BPs. Also, the former process-specific work product indicators 08-xx with 





their work product characteristics have been removed in favor of reallocating their content to newly defined information items. Reasons: 

1. The extra strategy BP and plan work product indicators could be misinterpreted in a way that an explicitly written document would be required. In practice, this has resulted in downrating BP1 if such an explicit document is not available. In some contexts this led to “over-engineered” processes. 

2. In a context where an explicitly written strategy document is necessary, the existence of a “strategy” BP and the “plan” work product indicator, respectively, could be misinterpreted by requiring exactly one single document, and/or following the same structure as given in the work product characteristics. 

3. That “strategy” BP is the “plan” work product indicator could be misinterpreted by requiring a more systematic and controlled approach at capability level 1 already. This makes the defined semantical distinction between – and the message behind – capability levels 1 and 2 become elusive. 

Consequently, assessment results on the same or on very similar contexts sometimes differed very significantly. 

- **2.3.8 Terminology – “Affected Party” (Level 1) vs. “Involved Party” (Level 2)** 

Processes at capability level 1 use the term “affected party” in the context of BP “Communicate.” This is to indicate that for every process instance A there is a downstream process instance B that requires the technical (i.e. capability level 1) output of A as a necessary input. Otherwise, process instance B would not be able to proceed, or update its output. 

In contrast, “involved party” at capability level 2 includes, but goes beyond “affected parties”. For example, there may be a stakeholder who 





- is passively kept in the information loop (e.g., a line manager, steering committee); 

- is providing input (e.g., a deadline, a particular resource) and only requiring a commitment, but no further active involvement. 

Affected parties thus are a subset of involved parties. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0066-03.png)


_Figure 2-7: Affected parties vs. involved parties_ 

# **2.3.9 No extra BP on evaluating alternative architectures** 

Since Automotive SPICE<sup>®</sup> 4.0, the base practice ‘Evaluate alternative architectures’ has been revised and integrated into SYS.3.BP3, SWE.2.BP3, and HWE.2.BP4. Documenting a rationale for each decision considered to be a key architectural decision of the chosen architecture is now required; Reason: it is considered of higher practical value to provide arguments why a given design was chosen rather than explaining which other particular approaches were not chosen. Furthermore, it can be considered that the former implies the latter. 

# **2.3.10 Terminology – “Measure” vs. “Metric”** 

In the English version, the term “measure” can mean both 

- “ _to find the size, quantity, etc. of something in standard units, ‘size/quantity’”_ and “ _… to judge the importance, value or effect of something_ ”, respectively, and 

- “ _a plan of action or something done._ ” 





Since it was one of the objectives for Automotive SPICE<sup>®</sup> 4.0 to employ terminology more homogeneously, the decision was made to use the following terms and meaning consistently: 

- Quantitative measurement – “metric 

- “A plan of action” – “measure” 

- “To act in an operational manner” – “action” 

# **2.3.11 "Agree" and "Summarize and Communicate"** 

The information flow on the left side of the "V" is ensured through a base practice "Communicate agreed ‘work product x’." The term "agreed" here means that there is a joint understanding between affected parties of what is meant by the content of the work product. 

The information flow on the right side of the "V" is ensured through a base practice "Summarize and communicate results." The term "Summarize" refers to abstracted information resulting from test executions made available to all affected parties. 

These communication-oriented base practices do not require a planning-based approach, nor a formal approval, confirmation, or release, as this is targeted at by GP 2.1.6 on capability level 2. At capability level 1 the communication-oriented base practices mean that the work products (or their content) are to be disseminated to affected parties. 

An overview of these aspects is shown in the following figure: 






![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0068-00.png)


<!-- Start of picture text -->
BP:  Communicate agreed   BP:  Summarize and communicate SYS.2 SYS.5 System Requirements Analysis System Verification SYS.3 SYS.4 System Architectural  System Integration and Design Integration Verification SWE.1 SWE.6 Software Requirements Analysis Software Verification SWE.2 SWE.5 Software Architectural  Software Integration and Design Integration Verification MLE.1 SWE.3 SWE.4 MLE.4 Machine Learning  Software Detailed Design  Software Unit Verification  Machine Learning Model Requirements Analysis and Unit Construction and Integration Verification Testing MLE.2 MLE.3 Machine Learning Architecture Machine Learning Training <!-- End of picture text -->

_Figure 2-8: “Agree” vs. “Summarize and communicate”_ 

# **2.3.12 "Element," "Component," and "Unit"** 

The following figure depicts the relationships between system elements, software components, and software units which are used consistently in the engineering processes. See the terminology in the Automotive SPICE<sup>®</sup> PRM/PAM _[AS41]_ to learn about the definitions of these terms. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0068-04.png)


<!-- Start of picture text -->
Element SYS.2 SYS.5 System Requirements  System Verification Analysis SYS.3 SYS.4 System Architectural  System Integration and Design Integration Verification SWE.1 SWE.6 Software Requirements  Software Verification Analysis Software SWE.2 SWE.5 Software Architectural  Software Component Verification Component Design and Integration Verification SWE.3 SWE.4 Software Unit Software Detailed Design  Software Unit Verification and Unit Construction <!-- End of picture text -->

_Figure 2-9: Element, component, and unit_ 





- **2.4 Software unit behavior and unit integration, component behavior, and software component-level verification** 

## **Software unit integration** 

When a software component comprises many software units it may – depending on the context and nature of the software component – be necessary to perform _intra-component_ unit integration verification first before the component itself is verified from a black-box perspective. It may have seemed obvious to add to SWE.4 three more BPs on the explicit specification, selection, and performing of software unit integration. 

However, there are also contexts in which such stepwise software unit integration is not applicable or technically does not add value. In such contexts, rating such additional BPs as “F” is considered a falsification of the message behind the rating value “F”, which is: “There is objective evidence (found during the assessment) that there is an actual operational workflow without any significant risk.” Also, rating such BPs as ‘N’ would possibly, and unnecessarily, reduce the PA 1.1 rating. Furthermore, acc.to ISO/IEC 33020 _[ISO33020]_ a rating of “not applicable” generally is not permitted. An alternative might have been to: 

- Introduce two different integration processes, one for the unit and one for the component levels. However, this would have unnecessarily increased the number of processes and introduced replication of BPs (e.g., Select..., Communicate…, etc.), neither of which were goals for Automotive SPICE<sup>®</sup> 4.0. 

- Combine SWE.2 and SWE.3. Still, this would not have made the left and right-side processes symmetrical as SWE.4 and SWE.5 would both trace to such a new combined process. 

- combine SWE.2 and SWE.3, and to establish a new process such as “Unit Implementation” around the BP “develop software units”. This would have made the processes on the left and right- 





hand side symmetrical. However, creating a full new process around one single BP “develop software units” appeared unnecessarily complex. 

For these reasons, the decision for Automotive SPICE<sup>®</sup> 4.0 was to express both levels of integration, namely software unit integration and software component integration into the full software, within SWE.5. This was done by SWE.5.BP1 and SWE.5.BP4, respectively, talking about 

- “software elements”, which is an umbrella term for software units and software components (see the Automotive SPICE<sup>®</sup> glossary), and 

- “integrating the software elements hierarchically until the software is fully integrated.” 

This should provide freedom for the assessed parties to define and explain which elements in their context are to be exactly integrated: software units alone, software components alone, or both. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0070-05.png)


_Figure 2-10: Software unit behavior and unit integration, component behavior, and software component-level verification_ 

See also Table _2-1_ 





_Table 2-1: SWE.x concepts since Automotive SPICE_<sup>_®_</sup> _version 4.0_ 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0071-01.png)


<!-- Start of picture text -->
Aspect  As addressed in process Software requirements SWE.1 Definition of the behavior of a single software component (as opposed to interactions between components) SWE.2 <!-- End of picture text -->





**Aspect** 

**As addressed in process** 

## Definition of the behavior of a single software unit 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0072-03.png)


SWE.3 

## Verification of a single software unit 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0072-06.png)


SWE.4 





**Aspect** 

**As addressed in process** 

Integration, and integration verification, of software units into their component 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0073-03.png)


SWE.5 

Verification of a single software component (prior to integration with other components) 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0073-06.png)


SWE.5 





**Aspect** 

**As addressed in process** 

Integration and integration verification of software components 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0074-03.png)


SWE.5 

## Verification of the integrated software 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0074-06.png)


SWE.6 

## **Software component standalone black-box verification** 

The “next step above” software unit integration is verifying a software component alone from a black-box perspective. However, this was not sufficiently expressed in Automotive SPICE<sup>®</sup> v3.1, see Table _2-1_ . 

For Automotive SPICE<sup>®</sup> 4.0 the decision was to embed this concept in SWE.5. It was not the decision to: 





- Introduce a new process outside SWE.4, SWE.5, and SWE.6. Reason: this would also have unnecessarily increased the number of processes and introduced replication of BPs (e.g., Select..., Communicate… etc.) redundant, neither of which were goals. 

- Add it to SWE.6. Reason: software component verification happens, from a lifecycle model perspective, after software unit integration but before the integration of all software components into the full software. Adding this concept to SWE.6 was considered to be less intuitive compared to the given solution of embedding it to SWE.5. Also, it would have made necessary traceability between SWE.6 and SWE.2 which, again, was not considered intuitive. 

As a trade-off between avoiding a mass of processes and BPs and maintaining best possible intuitiveness, the SWE.5 process since Automotive SPICE<sup>®</sup> 4.0 addresses all integration levels (see Figure 2-10). It combines the logical flow of integration of software units into their joint software component, software component standalone verification and integration of all software components into the full software. 

# **2.5 Application in specific environments** 

# **2.5.1 Model-based development** 

The approach of model-based development can be used for different purposes within the system and software development. For example, models can support the requirements elicitation process or the development of complex algorithms. 

Refer to subchapter 2.3.4 for the generic concept of consistency and traceability. 

## **2.5.1.1 Models need additional descriptions** 

Models can be used in different use cases within the development process (e.g., for requirements elicitation, architectural design, detailed design, code generation, verification); the use case of the 





model must be defined and documented, such as “the system architecture is documented using SysML.” 

Modeling notations may be graphical, textual, or a mixture of both and may differ depending on the use case for the model. The syntax and semantics of the notations shall be defined in a formal, semiformal, or informal way. 

Aspects (e.g., design decisions) that the modeling notations cannot express require additional descriptions in natural language (e.g., via text annotations). The corresponding information item characteristics (see Annex B in Automotive SPICE<sup>®</sup> PAM) give guidance for the aspects of the additional descriptions. 

The following rating rules must be interpreted in the respective context, process, and use case (e.g., if the model is used for software requirement elicitation, the corresponding indicator is SWE.1.BP1, if the model is used for software detailed design, the corresponding indicators are SWE.3.BP1, SWE.3.BP2, SWE.3.BP3). 

**Rating rules:** 

**[MBD.RL.1]** If the syntax and semantics of the model notation are not defined or not appropriate for the use case, the corresponding indicator shall be downrated. 

**[MBD.RL.2]** If the additional description is missing or insufficient, the corresponding indicator shall be downrated. 

**[MBD.RL.3]** If the additional description is documented in extra documents but associated with the model, the corresponding indicator shall not be downrated. 

## **2.5.1.2 Consistency of additional descriptions** 

Aspects that cannot be expressed by the modeling notation might be missing, if not documented in some other appropriate form. 

If the model itself is part of a development artifact, (e.g., for the use case of requirement elicitation the model is part of the requirement specification), it shall be ensured that this additional description in 





natural language of the model is considered in the following development process. 

**Rating rules:** 

**[MBD.RL.4]** If the additional description for the model is not considered in downstream processes, the corresponding indicator shall be downrated. 

## **2.5.1.3 Models for code generation** 

If automated code generation is used (a.k.a. graphical 

programming), then the basis for the code generation is 

- inherent in the design or 

- derived from the design (in which case traceability between model and design has to be established). 

Commonly, in the software design there is information that is not usable for code generation but is important to convey an understanding of the software. An example is textual annotations to graphical elements. 

Unit verification performed at the model level shall provide evidence for consistency of the software units with the software detailed design and with the software requirements. 

Traceability and consistency support the compliance of a model and code part. The consistency of additional descriptions with the model and/or with the auto-generated code must be established, such as by reviews. 

**Rating rules:** 

**[MBD.RL.5]** If there is no or insufficient evidence for compliance of the auto-generated code with the detailed design, then SWE.3.BP4 shall not be rated higher than P. 

_NOTE: this will include consistency with the nonfunctional software requirements by means of consistency and traceability between the detailed design and the software requirements._ 

**[MBD.RL.6]** If there is no static verification and unit testing performed on code automatically generated from the model by 





a qualified tool chain (and without any modification after generation), then SWE.4.BP3 shall not be downrated. 

_NOTE: Qualified tool chain for the code generation means that there is evidence that the generated code is correct and consistent with the model._ 

**[MBD.RL.7]** If there is no static verification and unit testing performed on code automatically generated from the model by a qualified tool chain (but has been modified after the generation), then SWE.4.BP3 shall be downrated. 

# **2.5.2 Agile environments** 

Agile software development is based on principles of the Agile Manifesto with the objective to create lightweight, adaptive development methods. Popular frameworks for agile software development are SCRUM, KANBAN, eXtreme Programming, and SAFe. 

Automotive SPICE<sup>®</sup> describes meaningful process principles but does not predefine any concrete lifecycle model, method, tool, templates, metrics, proceedings etc. (the WHAT level). This means the Automotive SPICE<sup>®</sup> content resides at a higher level of abstraction than any process implementation (the HOW level) to allow for maximum freedom, and, also, for benchmarking. In contrast, agile methods rather reside at the HOW level. Therefore, Automotive SPICE<sup>®</sup> and agile approaches cannot, by definition, contradict each other. The only valid question would be to ask whether concrete process implementations, following or including agile methods or not, actually satisfy the Automotive SPICE<sup>®</sup> principles. Automotive SPICE<sup>®</sup> does not predefine any type of lifecycle model like V- or Waterfall-model. For details see _[IntAgile]_ . 

Agile methods may support Automotive SPICE<sup>®</sup> requirements and should be compliant with required rules and standards. For example, non-functional requirements, review and documentation criteria or coding guidelines are valid in an agile and non-agile lifecycle. 

The rating rules in this chapter are based on practical experience and have no pretention of completeness. 





The documented practical experience within this chapter are partly not specific to agile development (e.g., missing software architecture) but have been detected often in Automotive SPICE<sup>®</sup> Assessments of projects with agile development methods. 

**2.5.2.1 Planning in agile environment** 

Customer planning requirements are equal in agile and non-agile development. Projects have to ensure that the technical content of features is delivered and bugs are fixed as agreed and scheduled. The planning methods may differ. 

Therefore, the agile project has to ensure that the project planning is in line with the customer release planning. 

For example, an agile SCRUM project will ensure that the sequence of sprint cycles will deliver the needed functionality corresponding to the customer requirements. Namely, the planning must ensure that the agreed features are developed and tested within the sprints before the planned release, and the planning has to be consistent across affected parties and agreed plans. 

**Rating rules:** 

**[AGE.RL.1]** If evidences from project planning (e.g., backlog, burn down chart and/or sprint planning) show gaps regarding the release planning and this aspect is significant, then the indicators MAN.3.BP4, MAN.3.BP9, and SPL.2.BP1 shall be downrated. 

Additionally, the remaining effort for function development until future deliveries and start of production shall be estimated and covered by available capacity to ensure that additional effort caused by underestimated tasks (e.g., user stories) is not summing up and impacts future project milestones. 

**[AGE.RL.2]** If remaining effort for features, which are to be delivered in the current or next release, is not estimated, then MAN.3.BP5 shall be downrated. 

## **2.5.2.2 Project lifecycle** 

The chosen project lifecycle should fit to the project scope, requirements, deliveries, complexity, etc. Therefore, it may be 





necessary to create a lifecycle according to a standard process with tailoring to meet the project needs. 

For example, the customer might continuously deliver requirements to the project and expect continuous integration by the project in order to monitor the progress of the product. An agile development process (e.g., SCRUM or Kanban) may support the customer requirements regarding progress monitoring and incremental requirements delivery. 

## **2.5.2.3 Management of requirements** 

In practice, some projects manage the requirements in a change or tracking tool in which the requirements are managed within tasks or change requests only. These solutions may have the benefit of tracing requirements to tasks and make coding easier but have the disadvantage that no overview of all requirements exists. This impacts the requirements review effectiveness regarding crossconsistency. Furthermore, without an overview of requirements, the maintenance of requirements is very difficult regarding impact analysis of changes and confirming all requirements are implemented completely. 

For example, a feature has different functions. In development, a first task is issued for development of the feature. During the development period, different change requests/tasks are assigned to the feature and implemented to add, change or delete functions of the feature. At project end the requirements of the feature can only be determined by assessing all tasks of the feature. 

## **2.5.2.4 Risk management** 

Customers, company or project requirements often demands integrating risk management for the development projects, and this risk management needs to be integrated into the agile project. 

For instance, risk management could be integrated into an agile project by incorporating risk assessments into sprint planning meetings and maintaining a risk register as part of the project backlog. 





## **2.5.2.5 Architecture** 

An architecture must be defined that identifies the components to be traced to the related requirements. 

Agile projects have to ensure that an architecture is developed and maintained and that traceability between architecture and requirements, architecture and detailed design, and architecture and integration verification is established. 

An example of a proceeding for architectural evolution within an agile environment can be that basic architecture and architecture rules are defined at project start and this architecture then being incrementally developed further within sprints (for SCRUM based projects). For all architectural modifications an impact analysis is performed. 

**Rating rules:** 

**[AGE.RL.3]** If the system architecture is modified incrementally including impact analysis, then SYS.3.BP1 shall not be downrated. **[AGE.RL.4]** If the software architecture is modified incrementally including impact analysis, then SWE.2.BP1 shall not be downrated. 

## **2.5.2.6 Verification** 

Verification of system and software artifacts needs to be established in development projects. Agile methods may combine verification levels. The agile project has then to ensure that the process purposes of all relevant verification processes are fulfilled by the defined activities. In such cases the related processes cannot be downrated. 

## **2.5.2.7 Independent quality assurance** 

Agile development methodologies may define generic role descriptions which need to be derived for the roles and responsibilities in the development project. By defining the responsibilities, the project has to ensure that work product and process quality assurance are performed at project level independently and performed objectively without conflicts of interest. 





## **2.5.2.8 Pair programming** 

An agile practice denoting one programmer writing code while (at least one) another one is reviewing each line of code and the other developer is typing it. Developers may switch those roles. 

**Rating rules:** 

**[AGE.RL.5]** If the way pair programming is technically performed is not in conflict with code review requirements in terms of formal reviews, inspections, walkthroughs, then SUP.1.BP3 and SWE.4.BP3 shall not be downrated. 





# **2.5.3 Development external to the assessed project (DEX)** 

## **2.5.3.1 General information** 

Automotive software-based systems are typically developed as a complex collaboration of system, hardware and software developers working in different organizations, and in development sites that can be distributed across different countries. These organizations include the assessed organization (project) and external organizations. 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0083-03.png)


<!-- Start of picture text -->
Development with process governance within  Development external to the assessed the assessed organization organization without process governance Providers of Purchased components Assessed project Providers of Open Source Software Vehicle manufacturer Development of reuse components (platform, legacy) Collaborating organizations without customer supplier relation ship Contracted suppliers applying the processes of the assessed project Contracted suppliers applying their own processes Assessed organization External organizations <!-- End of picture text -->

_Figure 2-11: Collaborating entities_ 

External organizations contribute to such product development based on contracts or commitments. Their activities are typically not performed under supervision of the assessed organization. External organizations include: 

- The vehicle manufacturer and its subsidiaries 





- Contracted suppliers 

- Contracted sub-suppliers 

- Contracted collaborating organizations not in a customersupplier relationship 

- Third-party organizations 


![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0084-04.png)


_Figure 2-12: Interdependencies of a project integrating products from other parties_ 

In an Automotive SPICE<sup>®</sup> assessment, the processes and practices shown in Table 2-2 apply in order to evaluate the processing of products and software developed externally to the assessed project. This includes products and software developed externally to the assessed project from, for example, collaborating entities, thirdparties, and reuse. 





_Table 2-2: Applicable processes for products that are developed external to the assessed project_ 

|**Business case**|**Support** **from** **oriinator**|**To be eva** **(if includ**|**luated in** **ed in ass**|**assesse** **essment s**|**d project** **cope)**||||
|---|---|---|---|---|---|---|---|---|
||**g**|**MAN.3** **BP.7**|**SUP.9** **SUP.1**|**SYS.2** **SYS.3** **SYS.4** **SYS.5**|**SWE.1** **SWE.2** **SWE.5** **SWE.6**|**HWE.1** **HWE.2** **HWE.3** **HWE.4**|**REU.2**|**ACQ.4**|
|Free and open- source software|||X||X||||
|Purchased products (COTS)|X|X||X|X|X|||
|Reused products|X|X|X|X|X|X|X||
|Products from vehicle manufacturer or its subsidiaries| X|X||X|X|X|||
|Products from contracted development supplier or sub- supplier|X|X||X|X|X||X|
|Products from (contracted) collaborating organizations that are not in a customer supplier relationship|X|X||X|X|X|||



The engineering activities of automotive software-based systems within an organization are not necessarily performed at one location. In the context of a project for the development of a particular product the necessary engineering resources, supporting resources and management resources may be distributed across separate departments, locations, buildings, third-party service providers, etc. 





In the planning phase of an assessment the sponsor and the lead assessor must determine whether locations and departments within an organization will be covered with one or separate assessments. 

If all locations and departments are performing their work based on a common standard process, it may be optimal to include them all in the assessment scope. If one location is solely responsible, for instance, for software testing, the interviews for this process shall be performed with only that location. 

When locations or departments have different processes, separate assessments could be performed, or a single assessment may be organized with defined process instances for the processes performed with the same purpose and outcomes (e.g., project management, quality assurance, configuration management). 

## **2.5.3.2 Maintain effective collaboration** 

Responsible roles within the project will maintain effective collaboration and communication including the definition of a consistent set of responsibilities to achieve the project goals. 

Depending on the assessment scope the following aspects must be evaluated for the interfaces regarding development activities that are performed and results that are provided externally to assessed project: 

- scope of work for all collaborating entities 

- definition of responsibilities 

- interfaces between overall plans, sub-project plans and plans for support organizations 

- monitoring of agreed commitments 

- communication between all entities 

- compatibility of status models for work products 

- providing necessary work products to collaborating entities 

- • preconditions to integrate work products from collaborating entities 

- escalation mechanisms when work product requirements are not met 





- verification and validation measures for the integration of system, hardware or software elements developed by different collaborating entities 

Based on vehicle manufacturer strategies, the vehicle manufacturer may deliver source or object code to the supplier’s software project. This means that the customer is part of the distributed development. 

**Rating rules:** 

**[DEX.RL.1]** If the scope of work is not defined for all collaborating entities, then MAN.3.BP1 shall not be rated higher than L. 

**[DEX.RL.2]** If the planning of the overall project and the collaborating entities show inconsistencies and this aspect is significant in the context of MAN.3.BP9, then MAN.3.BP9 shall be downrated. 

**[DEX.RL.3]** If the monitoring of the overall project does not detect deviations in fulfillment of agreed commitments from the collaborating entities and this aspect is significant in the context of MAN.3.BP7, then MAN.3.BP7 shall be downrated. 

**[DEX.RL.4]** If the information about the properties used for the exchange of configuration items appears to be incompatible, then SUP.8.BP2 shall be downrated. 

**[DEX.RL.5]** If preconditions for work products from collaborating entities to be integrated are not fulfilled and no appropriate reaction was started to resolve the issue, then SYS.4.BP3, HWE.3.BP2 or SWE.5.BP4 shall be downrated. 

**[DEX.RL.6]** If the supplier project does not comply with the agreements and the agreed rules for the products or software supplied by the customer and this aspect is significant in the context of MAN.3.BP7, then MAN.3.BP7 shall be downrated. 

**[DEX.RL.7]** If the customer of the assessed organization does not comply with the agreements and the agreed rules for the products or software supplied by the customer, then MAN.3.BP7 shall not be downrated but the noncompliance of the customer shall be documented in the assessment report. 





**[DEX.RL.8]** If escalation mechanisms across the sub-projects are not defined and this aspect is significant in the context of MAN.3.BP7 or SUP.1.BP7, then MAN.3.BP7 or SUP.1.BP7, respectively, shall be downrated. 

**2.5.3.3 Acceptance of software from collaborating entities** 

Evidence is needed that products or software from collaborating entities were verified according to pass/fail criteria defined in validation measures of the acquirer. These acceptance criteria may contain for example the review of the release documentation, fulfillment of coding guidelines and/or code coverage of manual and automated tests in compliance with the agreed requirements. 

For software without any support from a third-party provider (e.g., Free and Open-Source Software [ FOSS]), the project must define acceptance criteria based on their integration and test concepts. 

**Rating rules:** 

**[DEX.RL.9]** If the verification measures for system or software integration, respectively, do not include the verification of elements developed by different collaborating entities and this aspect is significant in the context of SWE.5.BP2 or SYS.4.BP1, then SWE.5.BP2 or SYS.4.BP1, respectively, shall be downrated. 

**[DEX.RL.10]** If no pass/fail criteria are defined to check the compliance of third-party products or software and this aspect is significant in the context of SWE.5.BP1 or SWE.5.BP2, then SWE.5.BP4 shall be downrated. 

**[DEX.RL.11]** If third party products or software is not checked for compliance with defined criteria that have to be fulfilled and this aspect is significant in the context of SWE.5.BP5, then SWE.5.BP5 shall be downrated. 

**2.5.3.4 Functional and non-functional requirements** 

The specification or the contractual basis of third-party products or software must cover functional and non-functional requirements. 

The requirements of the third-party products or software will be in line with requirements of the project. In case of products or software 





developed by a supplier based on project requirements the project has to transfer these requirements to the supplier and should use the associated tests as acceptance tests. 

For “commercial-off-the-shelf products or software” the project has to ensure that the commercial-off-the-shelf products or software complies with the requirements specified for the purchased products or software. The specified requirements should form the basis for acceptance testing of this kind of third-party products or software. 

The non-functional requirements may include, for example, quality requirements (such as specific coding guidelines or code metric targets) which are often used to support the verification process. 

In case the third-party software comes without any support (e.g., FOSS) then the project must ascertain that non-functional requirements are met, or that the third-party software (e.g., nonautomotive commercial-off-the-shelf software) is treated according to legacy software rules in the process on the management of products for reuse (see subchapter 3.32). 

In the context of this guideline, “legacy software” was / has been developed in a previously finished project (previous with regard to the project in the assessment scope) and was produced at least once. In an assessment, the development process used when developing the legacy software maybe unknown or may differ from the process used in the assessed project. 

**Rating rules:** 

**[DEX.RL.12]** If the properties of the products or software from collaborating entities are not in line with the requirements for the project and this aspect is significant in the context of the consistency and traceability indicators of SYS.3, SWE.2 or HWE.2, then these indicators shall be downrated. 

**[DEX.RL.13]** If legacy software is used in the assessed project and there is no evidence for measures proving that the legacy software fits to the project requirements, and this aspect is significant in the context of SWE.1.BP1, then SWE.1.BP1 shall be downrated. 





## **2.5.3.5 Software architecture** 

The software from collaborating entities and its interfaces (e.g., external API) must be considered, and put in context, in the software architecture. 

For example, a purchased operating system together with its interfaces, and how the operating system is connected to the relevant software architecture elements, has to be mentioned in the software architecture. 

**Rating rules:** 

**[DEX.RL.14]** If the interfaces of software from collaborating entities are not part of the software architecture and this aspect is significant in the context of SWE.2.BP1, then SWE.2.BP1 shall be downrated. 

**[DEX.RL.15]** If dynamic aspects of software from collaborating entities are not reflected in the software architecture and this aspect is significant in the context of SWE.2.BP2, then SWE.2.BP2 shall be downrated. 

**[DEX.RL.16]** If the external interfaces of third-party software are not reflected in the software architecture and this aspect is significant in the context of SWE.2.BP1, then SWE.2.BP1 shall be downrated. 

**[DEX.RL.17]** If reused components (e.g., platform and/or legacy software) used in the assessed project are not consistently reflected in the software architectural design and this aspect is significant in the context of SWE.2 BP1, then SWE2.BP1 shall be downrated. 

**2.5.3.6 Managing of Free and Open-Source Software (FOSS)** 

FOSS is source code that allows users to use and modify the software for any purpose. In any case, the open-source license agreement has to be fulfilled by the project. Otherwise, the project does not have the right to integrate and use the FOSS (e.g., opensource licenses shall be transferred to the customer, whereas some open-source licenses require disclosing the complete source code of the developed system). FOSS normally does not come with support, so the project must define and check rules whether those free software elements and the license fit to the project. 





_Note: FOSS is source code under an open-source software license agreement (e.g., GNU General Public License_ [GPL] _). Note: The rules for managing open-source software within a company are often called open-source policy._ 

**Rating rules:** 

**[DEX.RL.18]** If FOSS is not managed according to rules ensuring that the free and open-source software license agreement is fulfilled and this aspect is significant in the context of MAN.3.BP3, then MAN.3.BP3 shall be downrated. 





# **2.5.4 Application parameters** 

## **2.5.4.1 Interpretation of terms** 

In the following, the terms “calibration parameters” and “application parameters” are used synonymously. 

Automotive SPICE<sup>®</sup> 4.0 defines “application parameters” as follows: 

_An application parameter is a software variable containing data that can be changed at the system or software levels; they influence the system’s or software behavior and properties. The notion of application parameter is expressed in two ways: the specification (including variable names, the domain value range, technical data types, default values, physical unit (if applicable), the corresponding memory maps, respectively); the actual quantitative data value it receives by means of data application. Application parameters are not requirements. They are a technical implementation solution for configurability-oriented requirements_ . 

Application parameters can therefore generally be used for two scenarios: 

## **Influencing the implemented system behavior** 

The software makes the system behave according to the stored application parameter data not containing any executable or interpretable code, such as 

- the range of the window glass in a door system within which antitrap protection shall be active; 

- values for low idle speed, motor characteristic diagrams, etc.; 

- • product vehicle impacting system behavior, e.g., country codes, left-hand/right-hand steering, etc. 

## **Code selection** 

Code variants can be determined at compile-time by, for example, preprocessor commands or preprocessor variable settings of, for instance, the programming language C; as a result, the built program only contains to-be-executed code. In contrast, the expected executed code can also be determined later, namely, at 





runtime, depending on application parameter values evaluated ifclauses. 

In both scenarios, the actual data set can be flashed into the system by, for example, diagnosis jobs or end-of-line. 

In this document, compile-time variants are not addressed. 

## **2.5.4.2 Application parameters and requirements** 

In Automotive SPICE<sup>®</sup> the processes SYS.2, SWE.1, and HWE.1 do not explicitly mention application parameters. 

Reason: The SYS.2 process is about documenting requirements, meaning expectations free from design & implementation decisions from a black-box perspective (see also subchapter 2.3.3). Therefore, SYS.2 will not know whether the system is actually going to have software in it. This is a decision made in the context of SYS.3 (see also Automotive SPICE<sup>®</sup> PAM subchapter 3.4). 

What SYS.2, SWE.1, and HWE.1 can require however is “configurability” of a particular aspect. 

Simplified example: 

- Req #1: “The undervoltage boundary shall be configurable from 0[V] to 3.4[V].” 

- Req #2: “When the system detects undervoltage then the system shall shut down in less or equal 500[ms] with a tolerance of +50[ms].” 

In contrast, introducing application parameters (including the definition of the parameters’ variable names, technical data types, default values, etc.) is a software design decision for implementing such configurability requirements. Furthermore, software application parameters are only one out of several possible solutions for implementing a configurability requirement. An alternative implementation solution in hardware for the same requirement would be, for example, e-Fuses. 

Consequently, deciding on how many application parameters will be implemented in the software to express this and specific logical 





information (i.e., the parameters’ variable names, technical data types, default values etc.) are design decisions. 

**Rating rules:** 

**[APA.RL.1]** If the implemented application parameters and their values in the detailed design are inconsistent with configurability requirements, then SYS.3.BP1 and SYS.3.BP2 shall be downrated. 

**[APA.RL.2]** If the detailed design or the implementation does not include checking for allowed value ranges of application parameters, then SWE.3.BP2 or SWE.3.BP3, respectively, shall be downrated. 

## **2.5.4.3 Dependencies between parameters** 

Application parameters may have complex interdependencies: For instance, a particular parameter A may be exclusive to parameter B and C. Since application parameters are possible software solutions for configurability requirements, such interdependencies represent variants at the requirements level. 

Examples: 

- A navigational system for customer A additionally offers PointsOf-Interest while the variant for customer B does not 

- A fault diagnosis for a stuck relay is not required for a semiconductor solution of a power stage (e.g., pulse-width based activation an actuator) 

Depending on the complexity, the mastering of such variants at the requirements level can range from labeling requirements by, for example, meta-attributes in tools up to approaches as “feature trees.” 

- **2.5.4.4 Application parameters for code selection at runtime may represent product variants** 

Application parameters may represent product variants. Therefore, the verification parties should use a product sample that correctly represents the desired variant. Otherwise, verification might fail. This 





further emphasizes why studying the requirements by the verification personnel is necessary. 

## **Rating rules:** 

None. 

## **2.5.4.5 Treating application parameter information as configuration items** 

For any application parameter impacting software behavior representing software decisions at runtime, then the 

- a) variable names, 

- b) the domain value range, 

- c) technical data types, 

- d) default values, 

- e) physical unit (if applicable), and 

- f) corresponding memory maps 

are part of configuration items and subject to baselines. 

**Rating rules:** 

**[APA.RL.3]** If application parameters including all aspects above are not treated as configuration items, then SUP.8.BP1 shall be downrated. 

## **2.5.4.6 Quality assurance on parameter information** 

Quality assurance activities must not only include evaluating whether data ranges, default values, and final values are correct, but must also check for consistency of this information across all parameters. Quality assurance must also evaluate whether the chosen data values represent the desired product variants. This is particularly important if different parties are responsible for different application parameters (see “Responsibility for Application Parameters” chapter). 





## **Example 1:** 

The customer wants feature F1 only. Therefore, it was decided to choose product variant V2. However, erroneously both parameters X and Y were activated, resulting in the product actually realizing F1 _and_ F2, i.e., variant V1. This error should have been detected, for instance, by design or code reviews against the table. 

||Variant V1|Variant V2|Variant V3|
|---|---|---|---|
|Feature F1, activated by parameter X| x|x|-|
|Feature F2, activated by parameter Y| x|-|-|



## **Example 2:** 

The customer wants features F1 and F2 only. Therefore, it was decided to choose variant V1. Correspondingly, parameters X and Y were set. However, during requirements reviews, design reviews, and code reviews it remained unnoticed that parameter Y also activates feature F3, which was never wanted. 

||Variant V1|Variant V2|Variant V3|
|---|---|---|---|
|Feature F1, activated by parameter X|x|x|-|







|Feature F2, activated by parameter Y|x|-|-|
|---|---|---|---|
|Feature F3, also activated by parameter Y|-|x|-|



## **Rating rules:** 

**[APA.RL.4]** If application parameters do not receive quality assurance with respect to technical correctness, product variant consistency, then BP2 of SUP.1 shall be downrated. 

## **2.5.4.7 Change management related to application parameters** 

Furthermore, in the context of change request management (SUP.10) the impact of a change on application parameter information must be explicitly analyzed. For application parameters covering code selection at runtime, this means activating or deactivating features, thereby changing product variants, while for application parameters influencing the implemented system’s behavior this means changing the product application. 

## **Rating rules:** 

None. 

## **2.5.4.8 Application parameters and testing** 

Verification personnel should know about the configurability of undervoltage in the example in 2.5.4.2 as the verification measures shall be consistently traced to the requirements (SYS.2, SWE.1). 

Secondly, to prove configurability, the verification personnel will need to be able to modify application parameters. This is ensured by SYS.5.BP1 aspects a) to e), requiring: 





- a) “techniques,” e.g., equivalence classes and boundary values for the undervoltage example 

- b) “entry criteria,” such as the availability of, e.g., extra parameter files to be provided by, e.g, the software department 

- c) “infrastructure/environment setup” whereas alternatively, the testing personnel may use a flash adapter or a calibration tool together with, e.g., an *.a2l file (representing a parameter-address mapping) to be able to modify the parameters themselves 

The fact that, in practice, the verification personnel may of course be supported or advised by a requirements or software engineer here does not change the fact that the above information is a verification (SYS.4, SYS.5) rather than a requirement concern (SYS.2). Recall here that a PRM and PAM do not represent lifecycle models (see Automotive SPICE<sup>®</sup> 4.0 subchapter 3.3.4). 

**Rating rules:** 

**[APA.RL.5]** If samples that are used to perform verification measures do not reflect the correct application parameter settings, then BPs on “Verify…” or “perform verification” in SWE.4, SWE.5, SWE.6, SYS.4, or SYS.5, respectively, shall be downrated. 

## **2.5.4.9 Responsibility for application parameters** 

## **Application parameters for code selection at runtime** 

The responsibility of such application parameters for code selection at runtime (see 2.5.4.4) is upon the supplier. Therefore, they must not be altered by the customer, so no application parameter information is exposed. 

## **Parameters for influencing the implemented system behavior** 





Often the division of responsibility for application parameters does not follow the exact customer-supplier boundary. 

Examples: 

- A controller device supplier defines, and implements, all application parameters but the customer retains the right to alter some of them after the supplier’s delivery. 

- Owners of different reusable standard software components maintain their own local parameters. 

Some of the parameters shall not even be accessible to the customer. In such a situation, like for product liability purposes, the responsibility for each of the application parameters should be explicitly defined. This may be done, for instance, by an addendum to a development agreement interface. 

## **Rating Rules:** 

**[APA.RL.6]** If application parameter values can be or are altered at the product level by any other party than the product but responsibilities are not clearly defined, then MAN.3.BP7 shall be downrated. 





# **2.5.5 AI assistance in development** 

The use of AI assistant tools to support process activities and creation or update of output work products gets increasingly used in development. Thus, it is important for assessors to have an understanding how this should be evaluated in the context of an Automotive SPICE<sup>®</sup> assessment. 

ASPICE is a process assessment model that defines what a process shall consider, not how a process must be performed. Therefore, there is no limitation or recommendation regarding tool usage by Automotive SPICE<sup>®</sup> . 

For example, SYS.2.BP2 expects to "structure and prioritize the system requirements." This does not demand any particular way of doing it, which exact structures are needed or tool should be used. ASPICE may provide examples in the Notes; however, these are not normative requirements but represent guidance. The use of an AI engineering tool to support the creation and update of work products is a how-level decision. The ASPICE process itself can still be assessed based on the what-level practices. 

A potential assessment situation could be: 

During the interview session on SWE.3 “Software Detailed Design and Unit Construction” the software developer explains that he uses an AI tool to create the source code. After the AI tool has generated the source code, the developer reviews the results and corrects them if necessary. By doing this, the developer ensures the source code matches the detailed design and fulfills the coding guidelines. Based on the developer´s explanation, the assessor will perform spot checks to evaluate if the process indicator SWE.3.BP3 "Develop software units" is fulfilled. If no deviations are found, there is no negative impact on the rating of process attribute PA1.1 of the SWE.3 process. 

## **Why are the evaluation and correction of AI-generated content important?** 

Current AI tools sometimes create acceptable and accurate outputs. This may lead to the expectation that any AI output can be used as- 





is. However, less accurate and sometimes even unusable results are produced just as often as good ones. To address these deficits, additional manual verification and measures are required. 

Using AI engineering tools accelerates development but introduces additional risks due to their limitations. The assessed organization shall ensure with clear criteria that risks from AI engineering tools will be adequately handled. How this is done – whether through manual review, test driven development, or any other approach – is up to the specific process implementation. 

In an ASPICE assessment, the assessor team is responsible for considering the use of AI engineering tools adequately during the evaluation and rating. 

Using AI assistant tools may impact, among others, configuration management (SUP.8) and quality assurance (SUP.1) processes, as well as work product management (PA2.2). 

Examples to be considered during assessment include: 

- defining new configuration items, e.g., prompts used to generate source code 

- maintaining the list of development tools, e.g., approval of the usage of specific AI tools 

- version control of AI tools, models, and settings, because their behavior changes over time 

- ensuring required input/output work products used for AI assistance are under quality control 





# **2.5.6 Maintenance** 

This chapter concerns provisions of development projects for a later maintenance of their work results as well as development activities during maintenance of a software-based system. Use cases for these activities may be: 

- the consecutive adaption of features for enhancement of customer convenience 

- extending operational design domains 

- platform development for multiple customer projects with individual adaptions 

- replacing underlying hardware elements 

- fixing errors or incomplete releases 

- eliminating cybersecurity vulnerabilities 

- taking over and adapting project outcomes in other development projects 

The scope of the guidelines given here is, on one hand, for performing assessments in the development phase until the first start of production (SOP) to check whether the organization put measures in place to support a later carryover or maintenance of their work results. On the other hand, the guidelines can be applied as well for assessing a maintenance organization or projects with carryover of work results from organizations external to the assessed organization. Please refer also to chapters DEX (2.5.3) and REU.2 (3.32). 






![](images/ASPICE_BGB_2.1_Yellow-Volume_final-2.pdf-0103-00.png)


_Figure 2-13 General overview of projects during their lifecycle_ 

Many aspects relevant to the successful execution of maintenance are unfortunately not necessarily in scope of the project to be assessed. Processes concerning the overall supply chain, as well as specific contracting or legal clarifications are often performed by centralized departments or in the hands of customers. However, the active and running project to be assessed can still make important contributions. This chapter shall serve the assessors as a guide to use the existing framework and include additional indicators, for a successful preparation of a later maintenance phase, in order to determine potential risks and outline improvement potentials. 

Conducting valid interview sessions with respect to maintenance (before SOP) is challenging because the execution of specific product maintenance activities like the creation of post-release patches may not be observed during the regular project execution. Additionally, the performers of the maintenance phase, including potentially involved parties at the customers and suppliers, are typically also not yet named (and cannot be interviewed). Assessing into a vague future should be avoided in the same way as making assumptions based on the pure execution of the development phase. Defining a new process is not required, since the PRM tailored to project needs offers for assessments in each lifecycle phase the needed processes to be evaluated. The goal is to help to establish an awareness if basic preparations have been considered 





in the individual project process definitions, strategies, approaches and activities. Evidence of preparation can be found in, for example, how maintenance is anticipated in areas like 

- project management, 

- project agreements and documentation, 

- configuration management, 

- architectural design, 

- software construction practices, or 

- verification and validation. 

The focus should be on how well the current project team has structured the product and its documentation for an eventual handover and long-term maintainability rather than on the future performance of a separate maintenance organization. 

## **Project-, Problem Resolution-, Change Request- and Supplier Management** 

Even if the maintenance phase is decided to be carried out by a different team, in a different organization or country, the current project team is typically involved in the planning, preparation and executing of the handover. This may also include the identification of, for instance, the required skills and knowledge, project documentation including risk lists, and engineering artifacts relevant to the future maintenance team. Assessors should evaluate whether the current team has acknowledged the later maintenance team as a stakeholder. Indications for this may answer questions like: “Do the regulations for decision-making (e.g., change requests) consider the future maintainability/ potential limitations, and are sufficient levels of management identified as the maintenance may be a company level activity?” “Has an escalation and information management been agreed to by the customers and suppliers that includes regulations and contacts for post-development phases?” Are platform or supplier teams informed about customer project specific regulations and were the respective commitments obtained to ensure awareness and later availabilities?” 





This may not only concern the development work results themselves but also aspects like backup and storage timelines, traceability of component sources (e.g., via BOM methods), reachability via diagnosis functions, assessments and auditability or even adapted approval responsibilities and proceedings. Moreover, how projectspecific risks with respect to the challenges of the maintenance phase are handled and communicated to an overall organizational entity (e.g., maintenance department, organizational risk management) can be evaluated. 

## **Project Documentation** 

Typically, the overall project documentation is sparse, and the project teams may argue that they are sufficiently aware of the general status, the ceremonies as well as documentation of architecture, design, code, models or other work results. A later maintenance organization, however, may have never participated in the active development phase of the assessed project. They may have a different cultural background leading to very different interpretations or might have been trained based on other paradigms, eliminating the likeliness that they would make the same assumptions (e.g., “30 degrees” in a requirement might be interpreted in Europe most likely to be Celsius while in the US it would be Fahrenheit). 

The documentation and metrics (e.g., requirements, general coverage, comment code density) therefore should not only serve the current project team in the specific organizational unit but instead be fit for use in a more general manner. Considerations to be made may include, for instance, minimum criteria for documentation, glossaries, format, and applying internationally common language aspects and – if those are also checked as criteria in the regular work result – reviews of the project (as this may be considered for the SUP.1 rating). 

In a maintainability-oriented project, the awareness about good documentation is key to enable human understanding across time, cultures, and organizational changes. 

## **Configuration Management & Tools** 





Configuration Management (CM) is usually the backbone of successful projects, and its importance becomes even greater when the project is required to support a maintenance phase. In such cases, CM may not only ensure the integrity of all work products during development but also support the structured preservation of either the entire project environment and data for the maintenance phase or at least key artifacts. Further, Configuration-, Test-, Build- and Release Systems and toolchains may need to be documented in a way that they can be re-established when this becomes necessary. An additional strategic consideration could be to foresee redundant setups for the toolchains, in order to avoid a critical vendor dependency. Tool vendors may discontinue support for older software versions or move to cloud-based solutions which cannot be adapted to the original project demands. With maintainability in mind a setup/ tool/ license-oriented approach and risk management may cover all obligations of the full lifecycle and not just the immediate needs of the current development phase. 

Some typical questions that could be interesting to a later maintenance organization: “Which compilers in which setting were in use?” “Which targets in which configuration had been used for testing/ building/ approval?” “Which work-arounds and hacks had been applied to reach certain aspects or execute on preliminary targets?” “Which operating system was used with which drivers and configurations?” “Which software tools were in use that were not on the official company IT-supported tool list?” 

Information management may be established in a way that enables maintainers later to go beyond coverage reports and easily understand which artifacts of a baseline belonged logically to each other and form a consistent compound to be adapted. This could cover aspects like the applicable set of requirements, architecture, designs, known limitations/accepted risks in previous product releases as well as the specific units, components, test cases and the related variant and version information (e.g., which customer received what at which point in time based on which decisions, development state, tool setup and settings). 

Cybersecurity concepts as well as established organizational information management policies, may conflict with a pure “we keep 





everything” approach. This may have storage-cost-reasons or simply aim at preventing everyone from access to information like specific cybersecurity mechanisms, keys or privacy-related data (e.g., diagnostic data including geolocation of specific vehicles, real-world data used for training or testing, payment information in applications). In return it should be verified that this kind of information is available to a selected group of maintainers not only in the specific organization but also in alignment with customers and suppliers. 

For projects utilizing machine learning, artificial intelligence or other data intensive approaches, it may be wise to clarify which data is necessary to be kept (post-SOP) to enable efficient re-training as well as to satisfy the release-oriented verification and validation strategies. 





## **Architectural and Detailed Design** 

The ISO/IEC 25010 may be used in a project as meaningful foundation for the agreed upon quality properties of the work products and the related sub characteristics of maintainability: modularity, reusability, analyzability, modifiability and testability could be considered in the architectural principles and actively pursued throughout the design processes to “implement” maintainability. A process performance that emphasizes welldocumented interface definitions as well as suitable documentation of the architecture and design decisions, directly supports future maintenance activities. This includes documenting known limitations, design trade-offs, accepted risks, further reasons for selecting a particular solution as well as potential variation points for future adaptations. As no perfect freedom from interference implementation can be assumed in any case, the maintenanceoriented architectural documentation should empower the maintainer to effectively understand the potential influences and risks of adaptations. Cybersecurity strategies or obligations often expect the ability to act fast, precisely and effectively in order to prevent further damage. Without proper architectural preparation and overall project documentation, especially unplanned updates may require very specific and rare knowledge that might not be available on short notice. 

A project deemed to be relevant to maintenance may have considered in its architectures, for instance, providing the capability to independently switch off specific features or to add more features by ensuring upwards and downwards compatibility and a certain amount of available computing power and memory beyond the initial project scope. The successful and seamless application of patches may not only require the mechanisms for the update execution itself, but also sufficient extra space to download and store the update. 

## **Use of Free and Open-Source Software (FOSS)** 

The inclusion of Free and Open-Source Software (FOSS) in a project and throughout the supply chain introduces additional 





maintenance challenges and risks. Assessors can determine whether the project has thoroughly considered how updates will be acquired, especially in scenarios where the community dissolves, the software is forked, or future versions may become incompatible to the given project environment and boundaries (e.g., to be supported hardware). 

Beyond the expectation to comply with current license regulations, a project might have to consider how to react to potential license model changes potentially decided by the communities in the future. This may directly impact the applicability of future patches to the given customer regulations (e.g., blacklists). A potential project approach could be that alternative options are directly foreseen/ enabled in the architecture (e.g., by usage of standardized interfaces and wrapper mechanisms). Furthermore, it could be necessary to consider how vulnerabilities in an unknown code base, without proper documentation, could be treated in case the communities’ updates are insufficient, or not applicable at all. 

Many companies easily overlook the aspect that no binding contracts with the communities exist and no specific resolution can be enforced. Thus, the project could be demanded to assess whether it is legally permitted to modify the FOSS code under applicable license terms, and whether the future maintenance team will have the necessary technical expertise and capacity to support these components. If these aspects are not properly addressed, FOSS may become a significant liability. In some cases, the risks may be high enough to conclude that FOSS should be avoided altogether, unless its use is supported by a clear, feasible, and sustainable management approach. 

## **Verification and Validation (V&V)** 

The approaches for verification and validation (V&V) in maintenance related projects may not only consider the current and agreed requirements, but also whether the solution is enabled to support future extensions. This may include scenario-based checks if mechanisms for updates like flashing (e.g., Over-the-Air updating) are sufficiently working in various configurations and variants and also require cross-project customer (e.g., cloud/backend) and 





supplier involvement in related campaigns. If modularity is a paradigm of the architecture, this should be also reflected in the V&V approaches by checking if the system is still stable, robust, reliable and functional in case elements are removed or exchanged. 

Today`s V&V approaches often focus on the question if the defined package does what it is supposed to do, but seldomly on the question: “What happens if something is to be changed later?” In the context of cybersecurity, the V&V approaches may have to reflect, for instance, questions like if and how diagnosis and update interfaces can be monitored over time (e.g., up-to-date sufficiency of cybersecurity mechanisms). Thus, the overall setup may be required not only to be used in case of specific maintenance events but generally be kept up to date with new cases to cover the latest hacking approaches. 

The V&V approach and toolchain may also require to be over-sized to be able to cover the lack of capacities at suppliers (e.g., out of business or it is contractually agreed that the V&V sets are handed over), FOSS community outcomes (e.g., no coverage agreements) or those of other temporal project partners. As stated for other processes, the overall documentation and setup may need to consider the fact that it must be possible to be utilized by future organizations. Topics like experience-based testing are a viable asset to a test strategy, while the project may need to find ways to document this experience to make it available to later generations of testers. V&V suites may be structured in a way that ensures they can be reused, understood, and adapted later. Just like source code, test code and documentation should be written clearly, in natural language, and self-explanatory, suitable for someone who did not originally create it. Furthermore, for data intensive projects, the approaches for V&V in the maintenance phase may need to be elaborated during project execution to enable the configuration management and storage of large data sets while avoiding the high costs of re-acquiring data. 





