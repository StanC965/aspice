# **3. Process capability determination** 

The concept of process capability determination by using a process assessment model is based on a two-dimensional framework. The first dimension is provided by processes defined in a process reference model (process dimension). The second dimension consists of capability levels that are further subdivided into process attributes (capability dimension). The process attributes provide the measurable characteristics of process capability. 

The process assessment model selects processes from a process reference model and supplements with indicators. These indicators support the collection of objective evidence which enable an assessor to assign ratings for processes according to the capability dimension. 

The relationship is shown in Figure 1. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0013-06.png)


_Figure 1 — Process assessment model relationship_ 

> © VDA Quality Management Center 











## **3.1. Process reference model** 

Processes are clustered into process groups according to the domain of activities they address. 

These process groups are organized into the process categories: Primary processes, Organizational processes and Supporting processes. 

For each process a purpose statement is formulated that contains the unique functional objectives of the process when performed in a particular environment. For each purpose statement a list of specific outcomes is associated, as a list of expected positive results of the process performance. 

For the process dimension, the Automotive SPICE<sup>®</sup> process reference model provides the set of processes shown in Figure 2. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0014-07.png)


_Figure 2 — Automotive SPICE_<sup>_®_</sup> _process reference model - Overview_ 

### **3.1.1. Primary processes category** 

The primary processes category consists of processes that may apply for an acquirer of products from a supplier or may apply for product development when responding to stakeholder needs and delivering products including the engineering processes needed for specification, design, implementation, integration and verification. 

The primary processes category consists of the following groups: 

- the Acquisition process group 

- the Supply process group 

- the System Engineering process group 

- the Validation process group 

- the Software Engineering process group 

- the Machine Learning Engineering process group 

- the Hardware Engineering process group 

© VDA Quality Management Center 











The Acquisition process group (ACQ) consists of one process that is performed by the customer, or by the supplier when acting as a customer for its own suppliers, in order to acquire a product and/or service. 

### **ACQ.4** Supplier Monitoring 

The Supply process group (SPL) consists of one process performed by the supplier in order to supply a product and/or a service. 

### **SPL.2** Product Release 

The System Engineering process group (SYS) consists of processes addressing the elicitation and management of external and internal requirements, the definition of the system architecture and the integration and verification on the system level. 

|**SYS.1**|Requirements Elicitation|
|---|---|
|**SYS.2**|System Requirements Analysis|
|**SYS.3**|System Architectural Design|
|**SYS.4**|System Integration and Integration Verification|
|**SYS.5**|System Verification|



The Validation process group (VAL) consists of one process that is performed to provide evidence that the product to be delivered satisfies the expectations for its intended use. 

### **VAL.1** Validation 

The Software Engineering process group (SWE) consists of processes addressing the management of software requirements derived from the system requirements, the development of the corresponding software architecture and design as well as the implementation, integration and verification of the software. 

**SWE.1** Software Requirements Analysis **SWE.2** Software Architectural Design **SWE.3** Software Detailed Design and Unit Construction **SWE.4** Software Unit Verification **SWE.5** Software Component Verification and Integration Verification **SWE.6** Software Verification 

The Machine Learning Engineering process group (MLE) consists of processes addressing the management of ML requirements derived from the software requirements, the development of the corresponding ML architecture, the training of ML model, and testing of ML model against ML requirements. 

**MLE.1** Machine Learning Requirements Analysis **MLE.2** Machine Learning Architecture **MLE.3** Machine Learning Training **MLE.4** Machine Learning Model Testing 

The Hardware Engineering process group (HWE) consists of processes addressing the management of hardware requirements derived from the system requirements, the development of the corresponding hardware architecture and design as well as the verification of the hardware. 

© VDA Quality Management Center 











**HWE.1** Hardware Requirements Analysis **HWE.2** Hardware Design **HWE.3** Verification against Hardware Design **HWE.4** Verification against Hardware Requirements 

### **3.1.2. Supporting processes category** 

The supporting processes category consists of processes that may be employed by any of the other processes at various points in the lifecycle. 

**SUP.1** Quality Assurance **SUP.8** Configuration Management **SUP.9** Problem Resolution Management **SUP.10** Change Request Management **SUP.11** Machine Learning Data Management 

### **3.1.3. Organizational processes category** 

The organizational processes category consists of processes that develop process, product, and resource assets which, when used by projects in the organization, may help the organization achieve its business goals. 

The organizational processes category consists of the following groups: 

- the Management process group 

- the Process Improvement process group 

- the Reuse process group 

The Management process group (MAN) consists of processes that may be used by anyone who manages any type of project or process within the lifecycle. 

**MAN.3** Project Management **MAN.5** Risk Management **MAN.6** Measurement 

The Process Improvement process group (PIM) covers one process that contains practices to improve the processes performed in the organizational unit. 

### **PIM.3** Process Improvement 

The Reuse process group (REU) covers one process to systematically exploit reuse opportunities in organization’s product portfolio. 

**REU.2** Management of Products for Reuse 

> © VDA Quality Management Center 











## **3.2. Measurement framework** 

The measurement framework provides the necessary requirements and rules for the capability dimension. It defines a schema which enables an assessor to determine the Capability Level of a given process. These capability levels are defined as part of the measurement framework. 

To enable the rating, the measurement framework provides process attributes defining a measurable property of process capability. Each process attribute is assigned to a specific capability level. The extent of achievement of a certain process attribute is represented by means of a rating based on a defined rating scale. The rules from which an assessor can derive a final capability level for a given process are represented by a process capability level model. 

Automotive SPICE<sup>®</sup> defines its own measurement framework. 

_Note: The Automotive SPICE_<sup>_®_</sup> _measurement framework is an adaption of ISO/IEC 33020:2019. Text incorporated from ISO/IEC 33020 within this chapter is written in italic font and marked with a left side bar._ 

### **3.2.1. Process capability levels and process attributes** 

The process capability levels, and associated process attributes are described in detail in chapter 5. Process attributes are features of a process that can be evaluated on a scale of achievement, providing a measurement of the capability of the process. They are applicable to all processes. 

A capability level is characterized by one or more process attributes whose implementation results in a significant improvement in the capability to perform a process. Each attribute addresses a specific aspect of the capability level. The levels constitute a rational way of progressing through improvement of the capability of any process. 

There are six capability levels as listed in Table 3: 

|_Level 0:_ _Incompleteprocess_|_The process is not implemented or fails to achieve its process_ _purpose._|
|---|---|
|_Level 1:_ _Performedprocess_|_The implemented process achieves its process purpose._|
|_Level 2:_ _Managed process_|_The previously described performed process is now implemented in a_ _managed fashion (planned, monitored and adjusted) and its work_ _products are appropriately established, controlled and maintained._|
|_Level 3:_ _Establishedprocess_|_The previously described managed process is now implemented using_ _a defined process that is capable of achieving its process outcomes._|
|_Level 4:_ _Predictable process_|_The previously described established process now operates_ _predictively within defined limits to achieve its process outcomes._ _Quantitative management needs are identified, measurement data are_ _collected and analyzed to identify assignable causes of variation._ _Corrective action is taken to address assignable causes of variation._|
|_Level 5:_ _Innovating process_|_The previously described predictable process is now continually_ _improved to respond to organizational change._|



_Table 3 — Process capability levels_ 

© VDA Quality Management Center 











Within this process assessment model, the determination of capability is based upon the nine process attributes (PA) as listed in Table 4 — Process attributes. 

|**Attribute ID**|**Process Attributes**|
|---|---|
|_Level 0: Incompletep_|_rocess_|
|_Level 1: Performedp_|_rocess_|
|_PA 1.1_|_Processperformanceprocess attribute_|
|_Level 2: Managedpr _|_ocess_|
|_PA 2.1_|_Performance managementprocess attribute_|
|_PA 2.2_|_Workproduct managementprocess attribute_|
|_Level 3: Established_|_process_|
|_PA 3.1_|_Process definitionprocess attribute_|
|_PA 3.2_|_Process deploymentprocess attribute_|
| _Level 4: Predictable_| _process_ |
|_PA 4.1_|_Quantitative analysisprocess attribute_|
|_PA 4.2_|_Quantitative controlprocess attribute_|
|_Level 5: Innovating p _|_rocess_|
|_PA 5.1_|_Process innovationprocess attribute_|
|_PA 5.2_|_Process innovation implementationprocess attribute_|



_Table 4 — Process attributes_ 

### **3.2.2. Process attribute rating** 

To support the rating of process attributes, the measurement framework provides a defined rating scale with an option for refinement, different rating methods and different aggregation methods depending on the class of the assessment (e.g., required for organizational maturity assessments). 

### 3.2.2.1. <u>Rating scale</u> 

_Within this process measurement framework, a process attribute is a measureable property of process capability. A process attribute rating is a judgement of the degree of achievement of the process attribute for the assessed process._ 

The rating scale is shown in Table 5 — Rating scale. 

_Note: The rating scale is identical to ISO/IEC 33020:2019._ 

|_N_|_Not achieved_|_There is little or no evidence of achievement of the defined process_ _attribute in the assessedprocess._|
|---|---|---|
||_Partiall_|_There is some evidence of an approach to, and some achievement of,_|
|_P_|_y_ _achieved_|_the defined process attribute in the assessed process. Some aspects of_ _achievement of theprocess attribute may be unpredictable._|



> © VDA Quality Management Center 











|_L_|_Largely_ _achieved_|_There is evidence of a systematic approach to, and significant_ _achievement of, the defined process attribute in the assessed process._ _Some weaknesses related to this process attribute may exist in the_ _assessedprocess._|
|---|---|---|
|_F_|_Fully achieved_|_There is evidence of a complete and systematic approach to, and full_ _achievement of, the defined process attribute in the assessed process._ _No significant weaknesses related to this process attribute exist in the_ _assessedprocess._|



_Table 5 — Rating scale_ 

_The ordinal scale defined above shall be understood in terms of percentage achievement of a process attribute. The corresponding percentages shall be:_ 

|_N_|_Not achieved_|_0 to ≤ 15% achievement_|
|---|---|---|
|_P_|_Partially achieved_|_> 15% to ≤ 50% achievement_|
|_L_|_Largely achieved_|_> 50% to ≤ 85% achievement_|
|_F_|_Fully achieved_|_> 85% to ≤ 100% achievement_|



_Table 6 — Rating scale percentage values_ 

_The ordinal scale may be further refined for the measures P and L as defined below._ 

|_P-_|_Partially achieved:_|_There is some evidence of an approach to, and some achievement_ _of, the defined process attribute in the assessed process. Many_ _aspects of achievement of the process attribute may be_ _unpredictable._|
|---|---|---|
|_P+_|_Partially achieved:_|_There is some evidence of an approach to, and some achievement_ _of, the defined process attribute in the assessed process. Some_ _aspects of achievement of the process attribute may be_ _unpredictable._|
|_L-_|_Largely achieved:_|_There is evidence of a systematic approach to, and significant_ _achievement of, the defined process attribute in the assessed_ _process. Many weaknesses related to this process attribute may_ _exist in the assessedprocess._|
|_L+_|_Largely achieved:_|_There is evidence of a systematic approach to, and significant_ _achievement of, the defined process attribute in the assessed_ _process. Some weaknesses related to this process attribute may_ _exist in the assessedprocess._|



_Table 7 — Refinement of rating scale_ 

The corresponding percentages shall be: 

|**_P-_**|_Partially achieved -_|_> 15% to ≤ 32.5% achievement_|
|---|---|---|
|**_P+_**|_Partially achieved +_|_> 32.5 to ≤ 50% achievement_|
|**_L-_**|_Largely achieved -_|_> 50% to ≤ 67.5% achievement_|
|**_L+_**|_Largely achieved +_|_> 67.5% to ≤ 85% achievement_|



_Table 8 — Refined rating scale percentage values_ 

© VDA Quality Management Center 











### **3.2.3. Rating and aggregation method** 

Rating and aggregation methods are taken from ISO/IEC 33020:2019, which provides the following definitions: 

_A process outcome is the observable result of successful achievement of the process purpose._ 

_A process attribute outcome is the observable result of achievement of a specified process attribute._ 

_Process outcomes and process attribute outcomes may be characterised as an intermediate step to providing a process attribute rating._ 

_When performing rating, the rating method employed shall be specified relevant to the class of assessment. The following rating methods are defined._ 

_The use of rating method may vary according to the class, scope and context of an assessment. The lead assessor shall decide which (if any) rating method to use. The selected rating method(s) shall be specified in the assessment input and referenced in the assessment report._ 

ISO/IEC 33020:2019 provides the following 3 rating methods: 

### **_Rating method R1_** 

_The approach to process attribute rating shall satisfy the following conditions:_ 

_a) Each process outcome of each process within the scope of the assessment shall be characterized for each process instance, based on validated data;_ 

_b) Each process attribute outcome of each process attribute for each process within the scope of the assessment shall be characterized for each process instance, based on validated data;_ 

_c) Process outcome characterizations for all assessed process instances shall be aggregated to provide a process performance attribute achievement rating;_ 

_d) Process attribute outcome characterizations for all assessed process instances shall be aggregated to provide a process attribute achievement rating._ 

### **_Rating method R2_** 

_The approach to process attribute rating shall satisfy the following conditions:_ 

_a) Each process attribute for each process within the scope of the assessment shall be characterized for each process instance, based on validated data;_ 

_b) Process attribute characterizations for all assessed process instances shall be aggregated to provide a process attribute achievement rating._ 

### **_Rating method R3_** 

_Process attribute rating across assessed process instances shall be made without aggregation._ 

In principle the three rating methods defined in ISO/IEC 33020:2019 depend on 

- a) whether the rating is made only on process attribute level (Rating method 3 and 2) or – with more level of detail – both on process attribute and process attribute outcome level (Rating method 1); and 

- b) the type of aggregation ratings across the assessed process instances for each process 

© VDA Quality Management Center 











If a rating is performed for both process attributes and process attribute outcomes (Rating method 1), the result will be a process performance attribute outcome rating on level 1 and a process attribute achievement rating on higher levels. 

Depending on the class, scope and context of the assessment an aggregation within one process (one-dimensional, vertical aggregation), across multiple process instances (one-dimensional, horizontal aggregation) or both (two-dimensional, matrix aggregation) is performed. 

ISO/IEC 33020:2019 provides the following examples: 

_When performing an assessment, ratings may be summarized across one or two dimensions. For example, when rating a_ 

- _process attribute for a given process, one may aggregate ratings of the associated process (attribute) outcomes – such an aggregation will be performed as a vertical aggregation (one dimension)._ 

- _process (attribute) outcome for a given process attribute across multiple process instances, one may aggregate the ratings of the associated process instances for the given process (attribute) outcome such an aggregation will be performed as a horizontal aggregation (one dimension)_ 

- _process attribute for a given process, one may aggregate the ratings of all the process (attribute) outcomes for all the processes instances – such an aggregation will be performed as a matrix aggregation across the full scope of ratings (two dimensions)_ 

The standard defines different methods for aggregation. Further information can be taken from ISO/IEC 33020:2019. 

© VDA Quality Management Center 











### **3.2.4. Process capability level model** 

The process capability level achieved by a process shall be derived from the process attribute ratings for that process according to the process capability level model defined in Table 9 — Capability levels. 

The process capability level model defines the rules how the achievement of each level depends on the rating of the process attributes for the assessed and all lower levels. 

As a general rule the achievement of a given level requires a largely or fully achievement of the corresponding process attributes and a full achievement of any lower lying process attribute. 

|**Scale**|**Process attribute**|**Rating**|
|---|---|---|
|Level 1|PA 1.1: Processperformanceprocess attribute|Largelyor fully|
|Level 2|PA 1.1: Process performance process attribute PA 2.1: Process performance management process attribute PA 2.2: Workproduct managementprocess attribute|Fully Largely or fully Largelyor fully|
|Level 3|PA 1.1: Process performance process attribute PA 2.1: Process performance management process attribute PA 2.2: Work product management process attribute PA 3.1: Process definition process attribute PA 3.2: Process deploymentprocess attribute|Fully Fully Fully Largely or fully Largelyor fully|
||PA 1.1: Process performance process attribute PA 2.1: Process performance management process attribute PA 2.2: Work product management process attribute|Fully Fully Fully|
|Level 4|PA 3.1: Process definition process attribute PA 3.2: Process deployment process attribute PA 4.1: Quantitative analysis process attribute PA 4.2: Quantitative controlprocess attribute|Fully Fully Largely or fully Largelyor fully|
||PA 1.1: Process performance process attribute|Fully|
||PA 2.1: Process performance management process attribute PA 2.2: Work product management process attribute PA 3.1: Process definition process attribute|Fully Fully Fully|
|Level 5|PA 3.2: Process deployment process attribute|Fully|
||PA 4.1: Quantitative analysis process attribute PA 4.2: Quantitative control process attribute|Fully Fully|
||PA 5.1: Process innovation process attribute|Largely or fully|
||PA 5.2: Process innovation implementationprocess attribute|Largelyor fully|



_Table 9 — Capability levels and corresponding process attribute ratings_ 

© VDA Quality Management Center 











## **3.3. Process assessment model** 

The process assessment model offers indicators in order to identify whether the process outcomes and the process attribute outcomes (achievements) are present or absent in the instantiated processes of projects and organizational units. These indicators provide guidance for assessors in accumulating the necessary objective evidence to support judgments of capability. They are not intended to be regarded as a mandatory set of checklists to be followed. 

### **3.3.1. Assessment indicators** 

According to ISO/IEC 33004, a process assessment model needs to define a set of assessment indicators: 

### **_Assessment Indicators_** 

_A process assessment model shall be based on a set of assessment indicators that:_ 

_a) explicitly address the purpose and process outcomes, as defined in the selected process reference model, of each of the processes within the scope of the process assessment model;_ 

_b) demonstrate the achievement of the process attributes within the scope of the process assessment model;_ 

_c) demonstrate the achievement (where relevant) of the process quality levels within the scope of the process assessment model._ 

_The assessment indicators generally fall into three types:_ 

_a)_ **_practices_** _that support achievement of either the process purpose or the specific process attribute._ 

_b)_ **_information items_** _and their characteristics that demonstrate the respective achievements._ 

_c) resources and infrastructure that support the respective achievements._ 

_[ISO/IEC 33004:2015, 6.3.1]_ 

In this assessment model, only practices and information items are used. 

Practices represent activity-oriented indicators, whereas information items represent result-oriented indicators. Both practices and information items are used for judging objective evidence to be collected and accumulated in the performance of an assessment. 

As a first type of assessment indicator, practices are provided, which can be divided into two types: 

### **1. Base practices (BP), applying to capability level 1** 

They provide an indication of the extent of achievement of the process outcomes. Base practices relate to one or more process outcomes, thus being always process-specific and not generic. 

### **2. Generic practices (GP), applying to capability levels 1 to 5** 

They provide an indication of the extent of process attribute achievement. Generic practices relate to one or more process attribute achievements, thus applying to any process. 

As a second type of assessment indicators, **information items (II)** including their **characteristics (IIC)** are provided in Annex B. 

These are meant to offer a good practice and state-of-the-art knowledge guide for the assessor. Therefore, information items including their characteristics are supposed to be a quickly accessible information source during an assessment. 

© VDA Quality Management Center 











Information item characteristics shall not be interpreted as a required structure of a corresponding work product, which is defined by the project and organization, respectively. 

Please refer to chapter 3.3.2 for understanding the difference between information items and work products. 

ISO 33004:2015 requires the mapping of assessment indicators to process attributes as shown in Figure 1. 

The capability of a process on level 1 is only characterized by the measure of the extent to which the process outcomes are achieved. According to ISO 33003:2015, a measurement framework requires each level to reveal a process attribute. Therefore, the only process performance attribute for capability Level 1 (PA.1.1) has a single generic practice (GP 1.1.1) pointing as an editorial reference to the respective process performance indicators (see Figure 1 and chapter 4). 

The detailed mapping of base practices / indicators and generic practices / indicators to process outcomes and achievements, is provided in corresponding tables in chapter 4 and 5, respectively. 

### **3.3.2. Understanding information Items and work products** 

To judge the presence or absence of process outcomes and process attribute achievements, an assessment obtains objective evidence. All such evidence comes either from the examination of work products related to a specific output of the processes assessed, or from statements made by the performers and managers of the processes. Sources for such evidence are either repository content of the assessed processes, or testimony provided by the performers and managers of the assessed processes. 

As described in chapter 3.3.1, this process assessment model provides information items serving as indicators to guide the assessor when judging a process attribute achievement. 

### 3.3.2.1. <u>Information items versus work products</u> 

ISO/IEC 33001 provides the following definition of the term “information item”: 

### **_information item_** 

_separately identifiable body of information that is produced, stored, and delivered for human use_ 

_Note 1 to entry: An information item can be produced in several versions during a system, software, or service lifecycle. Syn: information product._ 

_[ISO/IEC 33001:2015, 3.1.4]_ 

_Note: Human use includes the information stored, managed and processed by a tool._ 

One common definition of the term “work product” is: 

### **_work product_** 

_artifact resulting from the execution of a process_ 

_[ISO/IEC/IEEE 24765:2017]_ 

Both terms are used in different context in an assessment: 

- Information items are defining relevant pieces of information used by the assessors to judge the achievement of process attributes. 

- Work products are produced by the organization assessed when performing, managing, establishing, analyzing and innovating processes. 

© VDA Quality Management Center 











Information items (together with their characteristics) are provided as guidance for “what to look for” when examining the work products available in the assessed organization. The extent of implementation of an information item (in line with its defined characteristics) in a related work product serves as objective evidence supporting the assessment of a particular process. A documented process and assessor judgment is needed to ensure that the process context (application domain, business purpose, development methodology, size of the organization, etc.) is considered when using this information. 

Information items shall therefore not be mistaken for the work product generated by the assessed organization itself. There is no 1:1 relationship between an information item and the work product taken as sample evidence by the assessor when assessing the achievement of a process outcome and process attribute achievements. An output generated by a process may comprise multiple information item characteristics, and multiple outputs may also contain the same information item characteristics. 

Information item characteristics should be considered as indicators when considering whether, given the context, a work product is contributing to the intended purpose of the process. Context-sensitivity means that assessor judgment is needed to ensure that the actual context (application domain, business purpose, development methodology, size of the organization, etc.) is considered when using the information items. 

### 3.3.2.2. <u>Types of work products</u> 

A work product to be considered as evidence when rating a process attribute may not necessary be outputs from the processes assessed but can also be originated from other processes of the organization. Once such a work product is used in the performance of a process under assessment, it may be considered by the assessor as objective evidence. 

In a lot of cases work products are comprising documentation aspects, such as specifications, reports, records, architectural designs, software code etc. 

Examples of work products not comprising any documentation aspects are software binaries, raw data, or a physical electronic hardware. 

### **3.3.3. Understanding the level of abstraction of a PAM** 

The term "process" can be understood at three levels of abstraction. Note that these levels of abstractions are not meant to define a strict black-or-white split, nor is it the aim to provide a scientific classification schema – the message here is to understand that, in practice, when it comes to the term "process" there are different abstraction levels, and that a PAM resides at the highest. 

> © VDA Quality Management Center 












![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0026-02.png)


<!-- Start of picture text -->
The "What" •  What is to be done •  Why it has to be done (Goals of the process) •  What are the technical dependencies Process Assessment Model(s) •  Methods, tools, templates, metrics The "How" •  Definitions of logical order, concrete workflows (How to achieve the goals) •  Authority and competence definitions Methods •  Tailoring The "Doing" •  Setup •  Performance according to the tailored (Performing the tasks to achieve  method the goals by using the methods) Execution <!-- End of picture text -->

_Figure 3 — Possible levels of abstraction for the term "process"_ 

Capturing experience acquired during product development (i.e., at the DOING level) in order to share this experience with others means creating a HOW level. However, a HOW is always specific to a particular context such as a company, an organizational unit, or a product line. For example, the HOW of a project, organizational unit, or company A is potentially not applicable as is to a project, organizational unit, or company B. However, both might be expected to adhere the principles represented by PAM indicators for process outcomes and process attribute achievements. These indicators are at the WHAT level while deciding on solutions for concrete templates, proceedings, and tooling etc. is left to the HOW level. 

### **3.3.4. Why a PRM and PAM are not a lifecycle model or development process blueprint** 

A lifecycle model defines phases and activities in a logical timely order, possibly including cycles or loops, and parallelization. For example, some standards such as ISO 26262 or ISO/SAE 21434 are centered around a lifecycle model (neither of these standards in fact represents a PRM according to ISO/IEC 33004). Companies, organizational units, or projects will interpret such general lifecycle models given in standards, and then detail it out into roles, organizational interactions and interfaces, tools or tool chains, work instructions, and artifacts. Lifecycle models therefore are a concept at the HOW level (see section 3.3.3). 

In contrast, a PRM/PAM according to ISO/IEC 33004 (formerly ISO/IEC 15504-2) is at the level of the WHAT by abstracting from any HOW level, see Figure 3 in section 3.3.3. In Automotive SPICE<sup>®</sup> , this has been, and is, indicated by the process MAN.3 Project Management requiring in BP2 “Define the project lifecycle”. A PRM/PAM groups a set of coherent and related characteristics of a particular technical topic and calls it ‘process’. In different terms, a process in a PRM represents a ‘distinct conceptual silo’. In this respect, a PRM/PAM 

- neither predefines, nor discourages, any order in which PRM processes or Base Practices are to be performed. Ultimately, in Automotive SPICE<sup>®</sup> consistency must be fulfilled as 

> © VDA Quality Management Center 











   - required by the traceability/consistency Base Practices in MAN.3 or SYS.x, SWE.x, and HWE.x; 

- does not predefine any particular work product structure, or work product blueprints. For example, the process SYS.2 does not mean that there shall be exactly one system requirements specification or repository containing everything derived from the stakeholders. 

As a consequence, it is the assessor’s responsibility to map the elements in such a HOW level to the Assessment Indicators in the PAM, see Figure 4. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0027-05.png)


<!-- Start of picture text -->
Methods Process Assessment Model(s) Execution … mapping the information to the indicators ... Performing interviews on the actual "Doing", Investigating work products and tool repositories, … … and determine the capability profile. Reading through the defined "How" 2 3 1 <!-- End of picture text -->

_Figure 4 — Performing a process assessment for determining process capability_ 

In this respect, a PRM or PAM further is not supposed to represent a product element hierarchy either. 

© VDA Quality Management Center 











