# **1. Introduction** 

### **1.1. Scope** 

Process assessment is a disciplined evaluation of an organizational unit’s processes for product development against a process assessment model. 

The Automotive SPICE<sup>®</sup> process assessment model (PAM) is intended for use when performing conformant assessments of the process capability on the development of embedded automotive systems. It was developed in accordance with the requirements of ISO/IEC 33004:2015. 

The Automotive SPICE®  process reference model (PRM), which was developed based on the ISO/IEC 12207, has further developed  and tailored to the specific needs of the automotive industry. If processes beyond the scope of Automotive SPICE<sup>®</sup> are needed, appropriate processes from other process reference models such as ISO/IEC 12207 or ISO/IEC/IEEE 15288 may be added based on the business needs of the organization. 

The PRM is incorporated in this document and is used in conjunction with the Automotive SPICE<sup>®</sup> process assessment model when performing an assessment. 

This Automotive SPICE<sup>®</sup> process assessment model contains a set of indicators to be considered when interpreting the intent of the Automotive SPICE<sup>®</sup> process reference model. These indicators may also be used when implementing a process improvement program. 

> © VDA Quality Management Center 











### **1.2. Terminology** 

Automotive SPICE<sup>®</sup> follows the following precedence for use of terminology: 

- ISO/IEC 33001 for assessment related terminology 

- ISO/IEC/IEEE 24765 

- Terms introduced by Automotive SPICE<sup>®</sup> 

- PMBOK® Guide – Fourth Edition 

- PAS 1883:2020 

- Oxford Dictionary 

|**Term**|**Origin**|**Description**|
|---|---|---|
|Activity|Automotive SPICE<sup>®</sup>V4.0|Execution of a task by a stakeholder or an involved party.|
|Application parameter|Automotive SPICE<sup>®</sup>V4.0|An application parameter is a software variable containing data that can be changed at the system or software levels; they influence the system’s or software behavior and properties. The notion of application parameter is expressed in two ways: • The specification (including variable names, the domain value range, technical data types, default values, physical unit (if applicable), the corresponding memory maps, respectively). • The actual quantitative data value it receives by means of data application. Application parameters are not requirements. They are a technical implementation solution for configurability-oriented requirements.|
|Approval|Automotive SPICE<sup>®</sup>V4.0|Written statement that a deliverable is fit for its intended use, and compliant with defined criteria.|
|Baseline|Automotive SPICE<sup>®</sup>V4.0|A defined and coherent set of read-only information, serving as an input information for the affected parties.|
|Deliverable|PMBOK<sup>®</sup>Guide – Fourth Edition|Any unique and verifiable product, result, or capability to perform a service that must be produced to complete a process, phase, or project. Often used more narrowly in reference to an external deliverable, which is a deliverable that is subject to approval by the project sponsor or customer.|
|Functional requirement|ISO/IEC/IEEE 24765|A statement that identifies what a product or process must accomplish to produce required behavior and/or results.|
|Hardware|Automotive SPICE<sup>®</sup>V4.0|Assembled and interconnected electrical or electronic hardware components or parts which perform analog or digital functions or operations.|
|Hardware component|Automotive SPICE<sup>®</sup>V4.0|Logical (e.g., functional block) or physical group of hardware parts realizing a functionality, which • cannot be realized by any of its hardware parts alone, e.g., voltage monitoring, power supply. • may be organized hierarchically, i.e., a hardware component can contain lower-level hardware components. _NOTE: Depending on the application, e.g., the populated_ _PCB, a system-on-chip, a microcontroller, or an SBC can be_ _considered a HW component._|



> © VDA Quality Management Center 











|Hardware element|Automotive SPICE<sup>®</sup>V4.0|Generic term; can represent a hardware component, a hardware part, a hardware interface, or the hardware.|
|---|---|---|
|Hardware part|Automotive SPICE<sup>®</sup>V4.0|Fundamental HW element the purpose and functionality of which cannot be further subdivided or separated. _NOTE: Examples are transistors, resistors, diodes, non-_ _populated PCB._ _NOTE: Depending on the application, e.g., a system-on-chip,_ _a microcontroller or an SBC can be considered a HW part._ _NOTE: the term ‘unit’ is considered to apply to the software_ _domain only. The term ‘hardware part’ can be viewed as the_ _hardware counterpart of ‘software unit’._|
|Hyperparameter|Automotive SPICE<sup>®</sup>V4.0|In machine learning, a hyperparameter is a parameter whose value is used to control the training of the ML model. Its value must be set between training iterations. Examples: learning rate, loss function, model depth, regularization constants.|
|Information need|Automotive SPICE<sup>®</sup>V4.0|The need for characterizing process or product related effectiveness and efficiency (used by MAN.6 and PA 4.1).|
|Machine Learning (ML)|Automotive SPICE<sup>®</sup>V4.0|In Automotive SPICE<sup>®</sup>Machine Learning (ML) describes the ability of software to learn from specific training data and to apply this knowledge to other similar tasks.|
|Measure|Automotive SPICE<sup>®</sup>V4.0|An activity to achieve a certain intent.|
|Measurement|Oxford Dictionary|The activity to find the size, quantity or degree of something.|
|Metric|Automotive SPICE<sup>®</sup>V4.0|A quantitative or qualitative measurable indicator that matches defined information needs.|
|Operational Design Domain|PAS 1883:2020|Operational Design Domain (ODD) is operating conditions under which a given overall system or feature thereof is specifically designed to function. This includes, but is not limited to, environmental, geographical, and time-of-day restrictions, and/or the requisite presence or absence of certain traffic or roadway characteristics.|
|Project|ISO/IEC/IEEE 24765|Endeavor with defined start and finish dates undertaken to create a product or service in accordance with specified resources and requirements.|
|Release|Automotive SPICE<sup>®</sup>V4.0|A product delivered to a customer, including a defined set of functionalities and properties.|
|Regression verification|Automotive SPICE<sup>®</sup>V4.0|Selective re-verification of elements to verify that modifications have not caused unintended effects.|
|Risk|ISO/IEC/IEEE 24765|The combination of the probability of occurrence and the consequences of a given future undesirable event.|



© VDA Quality Management Center 











|Software component|Automotive SPICE<sup>®</sup> V4.0|Software component in design and implementation-oriented processes: The software architecture decomposes the software into software components across appropriate hierarchical levels down to the lowest-level software components in a conceptual model. Software component in verification-oriented processes: The implementation of a SW component under verification is represented, e.g., as source code, object files, library file, executable, or executable model.|
|---|---|---|
|Software element|Automotive SPICE<sup>®</sup>V4.0|A software element is subject to integration within the software. Can represent a→SOFTWARE COMPONENTor→SOFTWARE UNIT|
|Software unit|Automotive SPICE<sup>®</sup>V4.0|Software unit in design and implementation-oriented processes: As a result of the decomposition of a software component in a conceptual model, the software is decomposed into software units. A software unit is decided not to be further subdivided. Software unit in verification-oriented processes: An implemented SW unit under verification is represented, e.g., as source code files, or an object file.|
|Stakeholder requirements|Automotive SPICE<sup>®</sup>V4.0|Any type of requirement for the stakeholders in the given context, e.g., customer requirement, supplier internal requirements (product-specific, platform etc.), legal requirements, regulatory requirements, statutory requirements, industry sector requirements, international standards, codes of practice etc. …|
|System|Automotive SPICE<sup>®</sup>V4.0|A collection of interacting components organized to accomplish a specific function or set of functions within a specific environment.|
|System Element|Automotive SPICE<sup>®</sup>V4.0|System elements can be: • Logical and structural objects at the architectural and design level. System elements can be further decomposed into more fine-grained system elements of the architecture or design across appropriate hierarchical levels. • Physical representations of these objects, or a combination, e.g., peripherals, sensors, actuators, mechanicalparts, software executables.|
|Task|Automotive SPICE<sup>®</sup>V4.0|A definition, but not the execution, of a coherent set of atomic actions.|
|Validation measure|Automotive SPICE<sup>®</sup>V4.0|Validation measure can be: • Operational use case testing under real-life conditions • Highly accelerated life testing (HALT) • Simulations under real-life conditions • End user trials • Panel or blind tests • Expertpanels|



© VDA Quality Management Center 











|Verification measure|Automotive SPICE<sup>®</sup>V4.0|Verification measure can be: • Test cases • Measurements • Calculations • Simulations • Reviews • Analyses Note, that in particular domains certain verification measures may not be applicable, e.g., software units generally cannot be verified by means of calculations or analyses.|
|---|---|---|



_Table 1 — Terminology_ 

## **1.3. Abbreviations** 

|BP|Base Practice|
|---|---|
|CCB|Change Control Board|
|CPU|Central Processing Unit|
|ECU|Electronic Control Unit|
|EEPROM|Electrically Erasable Programmable Read Only Memory|
|EOL|End-of-Line|
|FMEA|Failure Mode and Effect Analysis|
|FTA|Fault Tree Analysis|
|GP|Generic Practice|
|IEC|International Electrotechnical Commission|
|IEEE|Institute of Electrical and Electronics Engineers|
|ISO|International Organization for Standardization|
|MISRA|Motor Industry Software Reliability Association|
|ML|Machine Learning|
|ODD|Operational Design Domain|
|PA|Process Attribute|
|PAM|Process Assessment Model|
|PRM|Process Reference Model|
|RAM|Random Access Memory|
|ROM|Read Only Memory|
|SPICE|Systems/Software Process Improvement and Capability dEtermination|
|WP|Work Product|



_Table 2 — Abbreviation List_ 

> © VDA Quality Management Center 











