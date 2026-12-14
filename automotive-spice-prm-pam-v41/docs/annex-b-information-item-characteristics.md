# **Annex B Information Item Characteristics** 

The characteristics of the information items are defined using the schema in table B.1. See section 3.3.2 on the definition and explanation on how to interpret information items and their characteristics. 

|Information item identifier|An identifier number for the information item which is used to reference the information item.|
|---|---|
|Information item name|Provides an example of a typical name associated with the information item characteristics. This name is provided as an identifier of the type of information item the practice or process might produce. These information items would be expected to be part of work products in a project or organization, see also Section 3.3.2. Therefore, the structure of the information items varies.|
|Information item characteristics|Information items characteristic provide: • Purpose and scope of an information item as description • Items and elements that it typically identifies • Characteristics that can be included|
||• Examples of the characteristics, events when characteristics are observable • References to norms, standards and practitioners The assessor may use these in evaluating the samples provided by the organizational unit. It is not intended to use the listed characteristics as a checklist. Some characteristics may be contained in other work products, as it would be found appropriate in the assessed organization.|



_Table B.1 — Structure of information item characteristics (IIC) table_ 

|**ID**|**Name**|**Characteristics**|
|---|---|---|
|**01-03**|Software component|See definition in section 1.2. Identifies: • The Software element in the software architecture above the software unit level, or an implementation of such a software element. Includes: • Design model element, or executable source code such as libraries,modules,services or scripts.|
|**01-50**|Integrated software|A functional executable software which has been integrated from multiple software components. Identifies: • All configured software elements Includes: • Application parameter Examples and references: • Simulator with stubbing • Object code|
|**01-52**|Configuration item list|List of configurable items under configuration control. Identifies:|
|||• Name of configuration item • Work products • Unique reference to the configuration item Includes:|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||•|Configuration item attributes andproperties|
|**01-53**|Trained ML model|Resultin training Identifie • Includes • •|g output machine learning (ML) model of the ML process s: Set of weights optimized during the training : Software representing the ML architecture Set of hyperparameters|
|**01-54**|Hyperparameter|Settings process Identifie|or configurations that are used to control the learning of a machine learning model. s:|
|||• • • Includes|Description Initial value Value of the results of the ML training :|
|||• •|Number of epochs Scaling of network (number of layers or neurons per layer)|
|||Exampl •|es and references: Learningrate of training,Loss function|
|**02-01**|Commitment / agreement|Mutual a terms of Identifie|rrangement between two or more parties regarding a transaction or relationship. s: |
|||•|All involved parties|
|||• • • • Includes| Purpose of the collaboration Definitions Confidentiality Termination conditions :|
|||• • • •|Timings and durations Resources, for example people and equipment Efforts Facilities|
|||•|Responsibilities|
|**03-03**|Benchmarking data|Data res compari Identifie|ulting out of performance measurement to establish a son of performance values. s:|
|||• • • Includes|Measurement of current performance Historical and current values Criteria and information to be benchmarked :|
|||•|References to metric|
|||•| References to their purpose, for example: goals, process, product or involved market|
|**03-04**|Customer satisfaction data|Active a Identifie •|nd passive feedback information of a customer. s: Relatedproducts and services|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• Includes|Mechanism to collect data, for example field performance, survey, interview, meeting minutes, product demo :|
|||• • • • •|Notes Observations Trend data Opportunities Level of customer satisfaction|
|**03-06**|Process performance information|Measur indicato Identifie|ements about quantitative or qualitative measurable rs, that match information for performance evaluation. s:|
|||• • • • Includes • • • • • • Refer •|Measurement metrics for the calculation of the quantitatively or qualitatively measurable indicators Efforts Time Data : Performance level definition, for example usage of defined capacity, agreements. Targets definitions, for example throughput Utilization data of resources, for example up time, service outage time Time schedules Task completion criteria, for example: job run time Quality of process and work products, for example non conformances ratio ences and Examples: Process performance respective deliveries, service level,operationalperformance|
|**03-50**|Verification measure data|Data rec Identifie • • • • Includes •|orded during the execution of a verification measure. s: Logging data, for example raw data or tool generated output Values of measurements and calculations Protocols of simulations Review data : Findingrecords|
|**03-51**|Machine Learning data set|Selectio or test o Identifie|n of data for machine learning training and validation, f a machine learning model. s:|
|||• • • Includes • • •|Patterns Relationships Features : Annotations and labels ML Training and Validation Data Set ML Test Data Set|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|**03-53**|ML data|Data us Identifie • • • • Include •|ed for machine learning, attributed by metadata. s: Unique ID Attributes Data characteristics, for example audio recordings, sensor data, pictures and videos Data created by an algorithm s: Data created by processing of other data, for example added noise, changed colors or merged pictures|
|**03-54**|Hardware production data|Data us Identifie • • Include • Exampl •|ed and created during hardware production. s: Layout data, e.g., in GERBER format Test coverage s: Bill of material es and References: In semiconductor development, layout data can be mask data, for example in GDS2 format.|
|**04-02**|Domain architecture|High-lev Identifie • • • • • Include • • •|el design and structure specific to a domain. s: Domain model(s) tailored from Asset specifications Definition of boundaries and relationships with other domains, for example within a Domain Interface Specification Domain vocabulary Domain representation standard s: Justifying rationale for the chosen architecture Functions and features Capabilityand concepts of the domain|
|**04-04**|Software architecture|High-lev Identifie • • • • • • • • •|el design and structure of a software. s: Overall software structure Functional behavior of the software components Nonfunctional characteristics Settings for application parameters Technical characteristics of interfaces, for example application programming interface (API) Dynamic behavior within  different states and operating modes, for example: start-up, shutdown, calibration Timing definitions for example slices, cycle times Priorities, for example of processes and threats Events handling, for example interrupts with their priorities|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||Includes|:|
|||• •|Justifying rationale for the chosen architecture Explanatory annotations, for example with natural language,for single elements,diagrams or models.|
|**04-05**|Software detailed design|Internal Identifie • • • • • Includes • • • • Example •|structure and behavior of software elements. s: Control flows Format of input/output data Algorithms Data structures Variables : Justifying rationale for the chosen design Interfaces Explanatory annotations Elements of semi-formal language, for example UML, SysML s and references: Expression in formal or semi-formal language may be used in model based developed design.|
|**04-06**|System architecture|High lev Identifie • • • • • • • • Includes • • Example •|el design and structure of a system. s: Overview of the system structure System elements Behavior of system elements, for example operation modes, calibration sequences, performance. Behavior with the environment Interfaces between system elements and environment Hardware-software interfaces, for example input- output pins of microcontrollers Parameters, for example of resource and performance characteristics Domain specific engineering references, for example mechanical engineering evaluations for thermal influence. : Justifying rationale for the chosen architecture References to underlying architecture, for example Hardware architecture (04-52), Software architecture (04-06), or an ML-architecture (04-51) s and references: Vehicle wiring overview with identification of wiring technologies, control units and wireless interfaces for connectivity.|
|**04-51**|ML architecture|High-lev Identifie •|el design and structure of a machine learning system. s: Overall structure of the ML-based software element|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • • Includes • • • •|Elements including an ML model and other ML architectural elements Interfaces within the ML-based software element Interfaces to other software elements Resource consumption objectives : Justifying rationale for the chosen architecture Details of the ML model like used layers, activation functions, loss function, and backpropagation Hyperparameter ranges and initial values for training References to ML requirements|
|**04-52**|Hardware architecture|High-lev electron Identifie|el design and structure of physical components in an ic device system. s:|
|||• • • • Includes • • ~~•~~ • Exampl •|Overall hardware structure Hardware components Own developed and supplied hardware components Hardware component interfaces : Justifying rationale for the chosen architecture Relationship and dependency between hardware components Specifics for hardware variants Power supply, thermal and grounding concepts es and references: Integrated circuits (IC) components placement is documented on “floorplan” architecture document.|
|**04-53**|Hardware detailed design|Internal Identifie • • Includes|structure and behavior of hardware subsystems. s: Interconnections between the hardware parts Interfaces of the hardware parts :|
|||• • • • • •|Dynamic behavior in modes of operation and internal states, for example in power-up and power-down sequences. Timing specifications, for example frequencies and delays Technologies and their characteristics, for example modulations and filter settings. Justifying rationale for the chosen design References to datasheets, application notes Constraints for layout|
|**04-54**|Hardware schematics|Detailed hardwar Identifie|diagrams of components and connections of a e system. s:|
|||• • Includes|Hardware parts Connections of the hardware parts :|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||•|Identification information of hardware parts and variants.|
|**04-55**|Hardware layout|Physica within a Identifie|l arrangement of components on a circuit board or device. s:|
|||• • • • • Includes • Exampl • •|Placement of the hardware parts Manufacturing data, for example circuit paths, testing points material specific adaptations Shapes, masks, labels layout identification : Justifying rationale for the chosen design es and references: Printed circuit boards (PCB) layouts include vias, different layers Solderingmask|
|**04-56**|Hardware element interface|Descript compon Identifie • • • • • Includes • • • • Exampl •|ion of interactions between different physical ents within a hardware system. s: Electrical interconnections Thermal interfaces Electrical characteristics Signal tolerance Performance needs, for example bandwidth : Definition of output, input, type heat dissipation communication parameters signal parameters es and references: Standardized interfaces and protocols like SPI, I2C, CAN.|
|**06-04**|Training material|Resourc Identifie • • Includes • • • •|es created or used to support learning. s: Knowledge for operation, maintenance or development of systems. Area of application : Course listings and availability Procedures Guidance Trainingidentification information|
|**06-50**|Integration sequence instruction|Workflo systems Identifie •|w definition to combine, assemble or connect different or components into an integrated configuration. s: Physical elements, for example hardware, mechanical and wiringelements.|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • • Includes|Software Application parameters Sequences and order of integration Preconditions :|
|||• • •|Safety instructions Recovery or fallback procedures Verification activities|
|**06-51**|Tailoring guideline|Set of r require context.|ules to adapt processes, methods, documentation, or ments to a specific project, product, or organizational |
|||Identifie|s:|
|||• • • • Includes|Criteria for tailoring Proceeding of tailoring Approval conditions Integrity and consistency needs of the defined process :|
|||• • •|Tailoring matrix Tailoring triggers Assets of the definedprocess|
|**06-52**|Backup and recovery mechanism information|Process restore Identifie|es and tools used to create backups of data and it in case of loss or corruption. s:|
|||• •|Description and confirmation of backup and recovery mechanisms References to corresponding procedures or regulations|
|**07-04**|Process metric|• - - - -|Measurements about the process' performance: ability to produce sufficient work products adherence to the process time it takes to perform process defects related to the process|
|||• •|Measures the impact of process change Measures the efficiencyof theprocess|
|**07-51**|Measurement result|Outcom Identifie|e of gathering qualitative or quantitative data. s:|
|||• • • • • Includes|Data sources Data ownership Evaluation and measurement workflow Conformity requirements, for example on data protection Approval and acceptance criteria :|
|||• • •|Benchmarking needs Copyright Metric references, for example to process, project or qualitymetric|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||Exampl|es and References:|
|||• • •|Quality metrics could be identified in survey of the end customer, for example for usability, reliability and efficiency. Field failure measurement for performance of 5D cycle time. Project metrics for project management, for example resource utilization againstplan.|
|**07-61**|Quantitative process metric|Quantita characte Identifie|tive evaluation of measurable relationships and ristics of a process. s: |
|||• • • Includes|Measurable indicators Relationship of the quantitatively measurable indicators Trend evaluation : |
|||• • Exampl •|Process elements and descriptions Repositories and tools, for example to store historical data es and References: Information needs derived from businessgoals.|
|**07-62**|Process analysis technique|Workflo Identifie • • • Includes •|w description to control process within specific limits. s: Calculation specification, for example statistic algorithm Mathematical references Data structure : Frequencyof data collection|
|**07-63**|Process control limits|Bounda Identifie • •|ries used to monitor and manage a process. s: Quantitative control limits Relevantprocess metrics|
|**07-64**|Process measurement data|Data col Identifie|lected across process instances. s:|
|||• • • •|Attributes of data, for example timestamps Relation to process measurement metrics Storage and retrieval Controls over access|
|**08-53**|Scope of work|Definitio project o Identifie|n of tasks, responsibilities and deliverables of a r program. s:|
|||• • • • • •|Deliverables and their intended use Functional descriptions Deliveries and delivery dates Milestones Work products Activities|



> © VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • Includes|Out of scope definitions Acceptance requirements |
|||• • • •|Customer and market information Applicable standards and legal requirements Reuse options Integration of third-partydeliveries|
|**08-54**|Feasibility analysis|An eval within a Identifie • • Includes|uation of the ability to achieve the project objectives vailable time and resources. s: Available resources Efforts, for example variable and fixed duration activities :|
|||• • • •|Dependencies to supporting and shared resources Technical evaluation Recovery options Criticalpath analysis|
|**08-55**|Risk measure|Quantita Identifie|tive or qualitative value to express the level of a risk. s:|
|||• • • • Includes|Risk to be mitigated, avoided, or shared (transferred) Related activities Criteria for success or failure of activities Frequency of monitoring :|
|||• • • •|Exposure and detectability information Originator Alternative treatment options Risk justifications, for example as claims|
|**08-56**|Schedule|A plan t or activit Identifie|hat defines the times and sequences for events, tasks, ies. s:|
|||•|Activities|
|||• • • Includes|Timing requirements, for example start and due dates Dependencies between activities Critical path :|
|||• • • • •|Progress evaluation, for example completion of individual activities Scheduled resources Input data Evaluation of resource workload Shared resources|
|**08-57**|Validation measure selection set|A set of Identifie •|validation measures selected for a specific purpose. s: Validation measures|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• Include|Scope of their application, for example a variant, regression or a subcomponent s:|
|||• • •|Identification of the validation measures Criteria for re-validation, for example in the case of changes Dependencies|
|**08-58**|Verification measure selection set|A set of Identifie|verification measures selected for a specific purpose. s:|
|||• • Include|Verification measures Scope of their application, for example a product variant, regression or a subcomponent s:|
|||• • •|Identification of the verification measures Criteria for re-verification, for example in the case of changes Dependencies|
|**08-59**|Validation measure|Tool or measur intende Identifie|method used to ensure the accuracy and reliability of a ement or test under realistic conditions to validate the d use. s: |
|||•|Description of test scope|
|||• • • Include| Measurement to be performed during the test Test steps description Pass/fail criteria, for example from end user survey s: |
|||• •|Simulation scenarios Emulation|
|||• •|Entry criteria Techniques and resources|
|||• •|Validation environment setup and configuration Sequences|
|**08-60**|Verification measure|Tool or measur specifie Identifie|method used to ensure the accuracy and reliability of a ement or test under specified conditions to verify d functionality. s:|
|||• • • • • Include|Description of test scope, for example fault injection safety case Classifications, for example black-box or grey-box test Measurement to be performed during the test, for example an optical inspection Test steps description Pass/fail criteria, for example from end user survey s:|
|||• •|Simulation scenarios Emulation|
|||• •|Entry criteria Equivalence classes and boundaryvalues|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • •|Calculations and mathematical functions Techniques and resources, for example review verification Verification environment setup and configuration Sequences|
|**08-61**|Resource allocation|Distribu Identifie|tion of resources to tasks and locations. s:|
|||• • • • • • Include|Resources identification information Tasks Locations Timing needs Roles Restrictions of availability s:|
|||• • Exampl •|Workload evaluation Physical and material resources es and references: Resource allocation for a test team, for example persons,tool licenses,test hardware|
|**08-62**|Communication matrix|Relation manage Identifie|ships and dependencies of an organization to communication. s:|
|||• •|Affected internal and external stakeholders Roles|
|||• • • Include|Contact information Definition of affected interfaces between stakeholders Communication subject s:|
|||• •|Communication means and frequency Documentation needs of the communication, for example type of record.|
|**08-63**|Process monitoring method|Docume bounda Identifie|ntation of workflow to  measure and to control ries of a process. s:|
|||• • • • Include|Methods of analysis Measurements Criteria for monitoring Boundaries and limits of measures s:|
||| •| Measurement frequencyand technology|
|**08-64**|ML test approach|Approa Identifie|ch describing criteria and activities to test ML models. s:|
|||• • • • •|ML test scenarios Distribution of data characteristics, for example gender of persons or weather conditions Related ML requirements Pass/fail criteria Entryand exit criteria|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• Inclu •|Environment setup and configuration des: References,for example with test data set|
|**08-65**|ML training and validation approach|Approac model u task. Identifie|h describing method for evaluating a trained ML sing data to confirm its accuracy and for the intended s:|
|||• • • Includes • • • • •|Entry and exit criteria Approaches for hyperparameter tuning / optimization Approach for data set creation and modification : Training environment setup and configuration Resources Provision of input data Storage of output data Methods to control robustness, for example random dropout|
|**08-66**|Measures against deviations in quantitative process analysis|Definitio control. Identifie|n of corrective measures for quantitative process  s: |
|||• • • • •|Corrective measures Implementation boundaries Causes of variation Timing requirements Evaluation requirements,for example data filtering.|
|**10-00**|Process description|Descript Identifie|ion of a standard or a defined process. s:|
|||• • • • • Includes|Scope, purpose and intended use Activities including their description and dependencies Entry and exit criteria such as input information needed and expected outputs for activities Templates Guidance documents, for example guidelines, work instructions, standards or method descriptions :|
|||• • • •|Roles assigned to process activities, for example as RASIC or to work products Sequence and interaction of activities within the process Sequence and interaction of the process to other processes Tailoring guidelines|
|**10-50**|Role description|Definitio Identifie • • • •|n of a process role. s: Name/identifier Assigned activities, for example as RASIC Responsibilities Authorities|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• Include •|Required competencies, skills, and experience s: Reference toqualification methods|
|**10-51**|Qualification method description|Descrip Identifie • • • • • • Include •|tion of a qualification method for human resources. s: Competence category, for example product, process or tools Management level and title Subject specific needs Name Required level of knowledge, for example to standards and norms Type of method, for example as formal training, on the job, mentoring or coaching s: Reference to courses and trainingmaterial|
|**10-52**|Process resource and infrastructure description|Descrip Identifie • • • • • Include •|tion of a non-human resource. s: Facilities Tools and licenses Networks Services, for example by internal or external providers Samples s: Evidence for tool qualification if relevant, for example within safetycritical usage.|
|**11-03**|Release note|ocumenta Identifie • • • • • • • • • Include • • • • • • •|tion of content provided in the release. s: Set of functionalities provided in the release Limitations in relation to the committed scope Known non-conformities Application parameters Configurations and variants Unique name and version of the release. Additional or removed functionalities Changed or improved functionalities Documentation of resolved non-conformities s: Intended area and environment of usage Impact to other components linked to the release Upstream or downstream compatibility of delivered release Copyright and license information Result of verification and validation measures Approval for delivery of the release by responsible roles Dependencies to other linked products, for example hardware revision.|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|**11-04**|Product release package|Set of E Identifie|lements delivered in the product release. s:|
|||• • • • Includes • •|Physical components Elements necessary for intended use Warnings and alerts Application Parameters : Documentation to maintain or service the product Information for the user, for example installation and setup  instruction within a manual.|
|**11-05**|Software unit|Softwar Identifie • • Includes • Example •|e element not decomposed to a lower level. s: Single functions Set of functions : Intended use and defined functionality, for example within a specification or an agreement s and References: Representation of a software element at the lowest level in a conceptual model.|
|**11-06**|Integrated system|Set of el different Identifie • • Includes •|ements composed from units or integrated sub-systems. s: The intended use Boundaries, for example application parameters : All configured elements, for example references to requirements specification|
|**11-50**|Deployed ML model|Deploye Identifie • Example • •|d ML model s: The source code derived from the trained ML model that shall be executed in the target system. s and references: It may differ from the trained ML model which often requires powerful hardware and uses interpretative languages. The deployed ML model is usually written in programminglanguages like C/C++.|
|**12-03**|Reuse candidate|Descript Identifie • • • • • • •|ion of a product that might be reused. s: Name of the product Person responsible for the product Reuse goals and objectives List of reuse assets Issues/risks of reusing the product Person responsible for the qualification of the product to be reused Type of the product's provision, for example storage location or deliverydetails|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||Includes •|: Specific requirements|
|**13-06**|Delivery evidence|Evidenc custome Identifie|e of items shipped or electronically delivered to r. s: |
|||• • • • Includes •|Receiver Delivery address Delivery date Acknowledgment of receipt : Identification information|
|**13-07**|Problem|Descript Identifie|ion of an issue. s:|
|||• • • • • • • • • Includes • • •|Submitter Version it was identified Classification, for example criticality, urgency or relevance Project phase in which problem is recorded Owner Status Technical root cause Potential effects on other systems Expected closure date : Identification References to other affected domains, subprojects, or programs Relationships to dependencies like changes, preventive measures or otherproblems|
|**13-08**|Baseline|A coher complet and/or d any mor Identifie|ent set of work products which are consistent and e and may serve as basis for next process steps elivery. A baseline must be unique and not changed e. s:|
|||• • Includes|All work products belonging to the baseline References using the configuration item properties :|
|||• • •|Name Version State|
|**13-09**|Meeting support evidence|Agenda Identifie|and minutes of a meeting. s:|
|||• • • • • Includes|Name Purpose Date and place held Attendees Outcomes, decisions :|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • •|Reference to previous minutes Open issues Action points including responsibilities and due dates Next meeting|
|**13-13**|Product release approval|Evidenc Identifie|e of approval for a product release. s:|
|||• • • • Includes|Release date Name and role of approver Intended customer Restrictions and limitations for usage :|
|||• • •|Delivery / shipping address Release information of what is to be shipped or delivered If applicable,supplier approval evidence(s)|
|**13-14**|Progress status|Set of in perform to the fo Identifie|dicators to document the achievements created by ing process activities according to the committed work rmer phase. s:|
|||• • • • Includes • •|Status of work activities, for example in respect to a plan Evidence of the committed outcome Fulfilment of criteria within the state model Limitations of outcome or achievements in respect to the committed objectives, for example deviations of performed verification : Timing references, for example in relation to schedule, milestones Efforts|
|||Exampl •|es and references: Status of actualqualityagainstplannedquality|
|**13-16**|Change request|Reques outcom Identifie|t to change scope or impacts on planned activities or es. s:|
|||• • • • • • • Includes|Scope and purpose of the change activities Originator of the change Impacted operation environment Process performance Environment of usage for the process outcome Infrastructure or resources Documentation needs :|
|||• • • • •|Impacted outcomes and achievements Process objectives Approval for implementation of a change Limitations to be considered Criteria to verifythe fulfillment of the implementation|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|**13-18**|Quality conformance evidence|Docume Identifie|nts the fulfillment of quality related criteria. s:|
|||• • • • • • • Includes • •|Process performance Work product compliance Verification criteria Process outcomes Achievements Success factors Performance objectives : References to quality activities Data collected|
|||•|Measurement and calculation|
|**13-19**|Review evidence|A proof or a pro Identifie|to demonstrate a structured check of a work product cess has taken place. s:|
|||• • • • • • • Includes|Name and version of the review object Names and roles of the people who performed the review Date Status Review criteria, for example review method, coverage, justification Non-conformances found Improvement suggestions :|
|||• •|Documents considered, for example checklists, guidelines, work instructions Time spent|
|||•|Applicable standards|
|**13-24**|Validation results|Docume meets th Identifie|nted evidence confirming whether the end product e intended use expectations. s:|
|||• • • • • • •|Data, logs, feedback, or documentation Measures passed Measures not passed Measures not executed Rationale, for example security claims Information about the execution (date, participants, etc.) Abstraction or summaryof results|
|**13-50**|ML test results|Results Identifie|of ML test activities s:|
|||• • • • Includes •|Test data and logs Test data with correct results Test data with incorrect results Test data not executed, and a rationale : Information about the test execution (date, partici- pants,model version etc.)|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||•|Abstraction or summaryof ML test results|
|**13-51**|Consistency evidence|Evidenc relevant maturity lifecycle Identifie|e of information to be semantically coherent along artifacts, ensuring completeness, purpose and of processes, tasks and products throughout their . s:|
|||• • • • • Includes • Exampl •|Traceability information, for example hyperlinks, re- pository location or editorial references. Naming conventions Relevant artifacts Revision and revision history information Change documentation and analysis information : Meta-information, for example database identifiers, notes in Git commits comments es and References: Evidence of Definition of Done(DoD)adherence.|
|**13-52**|Communication evidence|Evidenc Identifie|e of interpersonal communication. s:|
|||• • • Includes|Scope of information Need for feedback, for example an expected confir- mation within one week Meta data, for example time when communication was done or how information was distributed. :|
|||• • Exampl • • • • • •|Personal information Work-flows, for example within tools es and References: E-mails and other forms of memos Verbal statements Meeting minutes, for example in standups Electronic media, for example webcasts, blog posts, intranet forum Chat protocols Wiki pages|
|||•|Photoprotocol|
|**13-53**|Qualification evidence|Evidenc intende Identifie|e that the products for reuse are qualified for the d use of the deliverable. s:|
|||• • • • • • • Includes|Qualification checklist Passed items Failed items Pending items Problems identified during qualification Recommendation of actions Conclusions of qualification :|
|||• • •|Risk analysis Approval Applicable standards|



> © VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|**13-55**|Process resource and infrastructure documentation|Docume defined maintain Identifie|ntation that the required resources for performing the process are made available, allocated, used and ed. s:|
|||• • • • • • Includes •|Information on availability, allocation and usage of resources Facilities Tools and corresponding licenses Networks Services Needs for samples, for example prototype protection : Maintenance information,if applicable|
|**14-01**|Change history|Structur object (d lifecycle Identifie|ed, chronological record of modifications made to an ocument, file, software component, etc.) over its . s:|
|||• • • •|Version information about changed object Date of change Description of change Originator|
|**14-02**|Corrective action|Activity r Identifie • • • • Includes|equired to resolve a problem. s: Initial problem description Ownership of activity Definition of solution(s) Series of actions :|
|||• • •|Timing needs, for example required closure or analysis date Status indicator Further activities needed, for example a follow up audit.|
|**14-10**|Work package|Activitie of work. Identifie • • • • • Includes • Example •|s required to be performed in order to complete a set  s: Activities to be performed Ownership, for example to a specific domain like verification. Dependencies to other activities and work products Input and output work products Required information : Estimation of efforts and duration s and References: Work package can be a statement of work document, for example to outsource activities to an engineering service.|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|**14-50**|Stakeholder groups|A group Identifie • • • Includes • Example • •|of people, relevant to a specific purpose or domain. s: Persons and group of persons Responsibilities of ownership Representatives and roles : Information needs, for example reporting content and frequency. s and references: Expert groups for specific domains, for example safety. Executive board|
|**14-53**|Role assignment|Assignm Identifie|ent of person(s) to roles. s:|
|||• • • • Includes • •|Required competencies Existing competencies Experiences Training related to role : Gap identification and guidance Approver|
|**14-54**|Hardware bill of materials|Descript included Identifie|ion of subcomponents, material and assemblies within a hardware product. s: |
|||• • • • Includes •|Type of components Number of hardware parts Supplier name Revision information : Structure and hierarchical information|
|**15-06**|Project status|Evaluate Identifie|d result for the relative state of a project s:|
|||• • • • Includes • • •|Progress and consistency to plans and schedule Completed tasks Relation to the intent of the project Resources usage, for example hardware, material, human resources : Deviations and justification Risks and opportunities to the planned progress and agreements Issues and actions|
|**15-07**|Reuse analysis evidence|Evaluati requirem project. Identifie •|on of suitability for an existing component, ent, design element, or process to be used in a new s: Constraints for reuse, for example known defects and vulnerabilities|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • • • Include|Related change of infrastructure and environment Functional fit Compatibility Dependencies Maturity s:|
|||• • Exampl •|Regulatory and standard differences Characteristics of domain specific architecture es and References: Reuse of an off-the-shelf component within a differentproduct line.|
|**15-09**|Risk status|Status o Identifie|r change of an identified risk. s:|
|||• • • • Include|Risk statement Sources of the risk Impact, for example in relation to severity and probability Owner s:|
|||• • •|Category Threshold value(s) Risk treatment activities and theirprogress|
|**15-12**|Problem status|Progres Identifie|s of problem resolution. s|
|||• • • Include|Containment and prevention activities Dependencies status References to status model s:|
|||•|Problem categories and classification|
|**15-13**|Assessment/audit result|Docume Identifie|ntation of results of an audit or assessment activity. s:|
|||• • • • • • Include|Gaps, potentials, weaknesses or non-conformances that require corrective actions Scope and purpose Context to the evaluations Results, for example rating by percentage or traffic lights Dates the activity was performed Requirements used s: |
|||•|Methods used|
|||• • • • • •| References to evidence Assumptions and limitations Organizational unit Sponsor information Assessment team Attendees|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|**15-16**|Improvement opportunity|Suggest or a new Identifie|ion or idea of an improvement related to a weakness capability. s: |
|||• • • Includes|Related problem and cause Value expected to benefit of, for example business opportunities or efficiency increases Penalties of losses for not making the improvement :|
|||• • •|Owner Decider and approve Evaluation of the improvement|
|**15-51**|Analysis results|Results Identifie • • • • • Includes|of analysis of an object or task. s: Object under analysis Analysis criteria Selection criteria or prioritization scheme Decision criteria Quality criteria :|
|||• • • Exampl •|Decisions and selections performed Assumptions and constraints Evaluation criteria, for example correctness, com- pleteness or consistency to a work product es and references: Verifiability analysis results, for example when a test machine becomes defective|
|||•|Results of a feasibilityanalysis|
|**15-52**|Verification results|Results Identifie|of verification activities. s:|
||| • • • • • • Includes| Identification information Log data Passed and failed results Not executed/blocked verification activities Test execution details, for example tester name, role. Timing information :|
|||• •|Summary of verification results References, for example to problem resolution ac- tions.|
|**15-54**|Tailoring documentation|Context standar Identifie|specific use evaluation results and adaptations to a d process. s:|
|||• • • Includes • •|Applied criteria for tailoring Evidence of adaptations made to the standard process, for example meeting organization changes. Reference to standard process and version, for example adaptation of lifecycle : Traceability information Methods,tools and techniques|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• Example •|Formalities for regulation compliance and conformities. s and References: Project management tailoring for development in an agile approach.|
|**15-55**|Problem analysis evidence|Element perform Identifie|s and documents proving a problem analysis is ed. s:|
|||• • • • • Includes • •|Analyst and owner Affected and involved parties Context and root cause of the problem Analysis results and summary Potential impact, for example as severity or cost calculation : Date of the analysis Potential solution(s)|
|**15-56**|Configuration status|Summar Identifie|y of configuration management records and status. s:|
|||• • • •|Version and change history information Baseline identification Status of configuration items (CI) integrity and consistency Identified deviations, for example missing CI, performance metric deviations|
|**15-57**|Quantitative process analysis results|Quantita Identifie • • Includes|tive analysis results of a process. s: Results to defined, measurable outputs, for example cycle time, defect density, process yield Distribution results :|
|||• • • Example •|Trend analysis Statistical control evaluation Quantitative control limits s and references: Lean Six Sigma analysis with evaluation of process capabilityindices(Cpk)|
|**15-58**|Common cause of variation analysis results|Results Identifie • • • Includes •|of variation analysis specific for common cause. s: References of common causes Deviations of the quantitative performance of process instances Distributions of the quantitative performance of process instances : Quantitative control limits|
|**16-03**|Configuration management system|System product|to manage configurations throughout a project or life cycle, providing integrity, consistency and control.|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||Identifie|s:|
|||• • • • • Includes • • Exampl •|Configuration items to be controlled, for example documents, hardware or tools Configuration information, for example to a status model Repository Baselines Changes and change status : Reporting requirements Workflow of recovery and other containment activities, for example security fire drills. es and References: NASA defines it as technical management discipline that provides visibility and control over performance, functional, and physical characteristics of a product, preventing incorrect or unsafe configurations from beingreleased.|
|**16-06**|Process repository|Controll of a pro Identifie|ed storage location for configuration related artefacts cess. s:|
|||• • • • • • Includes • •|Artefacts, for example process descriptions Assets of the process Access control Changes to artefacts Version information Meta data, for example name, attributes, reference links. : Storage and retrieval characteristics, for example in archiving processes Status information|
|**16-50**|Organizational structure|Hierarch persons Identifie • • • Includes • •|ical overview and structure of a set of groups and interacting with each other for a specific activity. s: Hierarchical and functional reporting lines Ownership and responsibilities Organizational units : Interfaces Locations|
|||•|Communication details|
|**16-52**|ML data management system|Data ma enginee Identifie|nagement system supporting machine learning ring (MLE). s:|
|||• • • •|Data management activities Data collection workflow Labeling, Annotations and description Ingestion|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • Includes • • Example •|Exploration and profiling workflows Procedure of structuring and cleansing Related phases of engineering, for example ML training : References to configuration management Information of data sources s and References: Supports the relevant sources of ML data|
|**17-00**|Requirement|Stateme characte and nec Identifie|nt that identifies an operational, functional, or design ristic, which is unambiguous, testable, measurable, essary for product or process acceptability. s:|
|||•|Expectation of functions and capabilities (e.g., non- functional requirements)|
|||• • • Includes|Owner and origin of the requirement Identification information Boundaries, for example target price range :|
|||• • • • Example • • • •|Stakeholder viewpoint, for example black-box per- spective Design constraints, for example predefined and nec- essary implementation details. Tolerances Domain specific details, for example of safety and privacy standards s and references: ISO/IEC directive quote: “_expression, in the content of_ _a document, that conveys objectively verifiable criteria_ _to be fulfilled and from which no deviation is permitted_ _if conformance with the document is to be claimed_” ISO/IEC 42010:2007 Hardware level requirements for example mission profile, storage requirements of environment bound- ary definitions during environment test. Operational expectations for example power con- sumption, crank behavior, heat dissipation bounda- ries.|
|||•|Resource constraints, for example performance and memoryspace definition.|
|**17-05**|Requirements for work products|Stateme characte Identifie|nt that identifies a textual, functional, or design ristic, necessary for work products. s:|
|||• • • • • • Includes|Expectation to content and structure Owner and origin of the requirement Control and approval mechanism Identification information Access rights Status model references, for example as mainte- nance and disposal requirements :|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• • • • •|References to documentation templates Table of content or other overview documentation Design constraints, for example predefined and nec- essary implementation details. Tolerances Domain specific details, for example of safety and privacystandards|
|**17-54**|Requirement attribute|Informat context Identifie • Includes • •|ion supporting structuring of requirements for specific or intent. s: Context and intent of requirement : Meta-attributes Solution intent|
|**17-55**|Resource needs|Identific Identifie|ation of required resources for process performance. s:|
|||• • • • • • • • Includes •|Human resources Competencies Skills and authorities Material Infrastructure and equipment Tooling Time Budgets : Relation to work breakdown structure and planning information|
|**17-57**|Special characteristics|Product complia and ther Identifie|or process characteristics that impact safety, legal nce, fit, function, performance, or further processing, efore require special treatment. s:|
|||• • • • • Includes • Exampl • •|Product characteristics Production process parameters Domain impact references, for example security. References to regulations (compliance) Conformity requirements : Processing and performance requirements es and References: IATF 16949, VDA 6.x Guidelines, ISO 26262, ISO/SAE 21434 FMEA rating within FMEA can consider special characteristics.|
|**18-06**|Product release criteria|Conditio delivery Identifie|ns to be satisfied prior to authorization of a product for . s:|
|||• • •|Release type and status Elements of the release Completeness conditions|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||•|Documentation needs|
|||Includes|:|
|||• • • Example •|Adequacy considerations Coverage Limits, for example the maximum of residing risk in a product. s and References: Acceptance conditions for an engineering service product to a specific milestone.|
|**18-07**|Quality criteria|Specifie process Identifie|d requirements to determine whether a product, , or service conforms to quality objectives. s:|
|||• • • • • • Includes|Measurement needs Timings Required elements Needs for completeness Accuracy Performance needs :|
|||• • • • Example|Thresholds Tolerance level Attributes Compliance and conformance references s and References:|
|||•|Conformance requirements specifying a specific set of values to be within a defined range.|
|**18-52**|Escalation path|A seque which a commun Identifie|nce of organizational levels or responsible roles to n unresolved issue, deviation, or risk shall be icated in order to decision-making. s:|
|||• • • • Includes|Trigger conditions Stakeholders and roles Escalation methods Decision authority :|
|||• • Example|Level specific conditions for an escalation. Communication and documentation requirements s and References:|
|||•|A task force group requested by a customer includes an escalationpath|
|**18-53**|Configuration item selection criteria|Rules or included Identifie|parameters to determine  elements of a system to be under configuration control. s:|
||| • • • Includes • •| Stakeholder needs Regulatory needs Configuration item identification requirements : Type of work products Classification characteristic|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||Exampl|es and References:|
|||• •|Maintainability requirement of software evaluation work products. Traceabilityrequirements of suppliergoods.|
|**18-57**|Change analysis criteria|Definitio Identifie|n of criteria to be included in the analysis of a change s: |
|||• • •|Resource requirements Timing needs, for example to a project schedule Risks and opportunities|
|**18-58**|Process performance objectives|Descript by a pro Identifie|ion of performance goals and targets to be achieved cess. s:|
|||• • • • Includes • Exampl • • • •|Evaluation criteria Metrics, for example number of change requests Timing definitions, for example duration until change requests are to be analyzed Events, for example demonstration milestone : Assumptions and constraints es and References: Effort or cost targets Budget limitations Frequency of tasks Limits ofparallel work items for an employee|
|**18-59**|Review and approval criteria for work products|Specific Identifie • • • Includes • Exampl •|ation of review and approval criteria for work products. s: Review conditions Timing needs, for example a specific milestone Review methods, for example inspection or peer review : Approval definition es and References: Definition when and how to perform a walkthrough meeting.|
|**18-70**|Business goals|Explana Identifie • • • • • Includes • • • Exampl|tion of business goals. s: Requirements for the business needs Associations to other goals Reasons and rationales for the goals Authorization level Timeframe : Degree of the need Effect on the business, for example in case of delay. Assumptions and constraints es and References:|



© VDA Quality Management Center 











|**ID**|**Name**|**Charact**|**eristics**|
|---|---|---|---|
|||• •|Enabler program of a new technical capability in production. Demonstrations of a prototype to customer may be used to evaluate and gain feedback to business goals.|
|**18-80**|Process improvement opportunity|Cause o Identifie • • • • • Includes • • • Exampl • • •|f an improvement need. s: Improvement objectives, for example a specific business goal Organizational scope Process scope Qualitative evaluation Quantitative evaluation : Activities Stakeholders Priorities es and References: Best practice analysis State-of-the-art observations Market studies|
|**18-81**|Improvement evaluation results|Evaluati improve Identifie|on result of the effects of realized changes initiated for ment. s:|
|||• • • Includes|Expected benefits Conditions, for example evaluation cycle time Constraints and assumptions :|
|||• • • Exampl|Tactical level impact Strategical level impact Operational level impact es and References:|
|||• •|Cycle time of a changed problem resolution process for optical hardware inspection. ISO/IEC TR33014 Guide forprocess improvement|
|**19-01**|Process performance strategy|Descript of a pro Identifie|ion of an approach to achieve performance objectives cess. s:|
|||• • • Includes|Proceedings Methodology Scope of the strategy :|
|||• • • Exampl • •|Monitoring requirements, for example of performance Domain specific references Socio-cultural differences es and References: Performance specific to development sites Configuration management approaches for software|



> © VDA Quality Management Center 











|**ID**|**Name**|**Characteristics**|
|---|---|---|
|**19-50**|ML data quality approach|Approach describing criteria and activities to satisfy ML data quality goals. Identifies: • Quality criteria for example relevant data sources. • Analysis activities of the data Includes: • Reliability and consistency of labeling • Completeness against ML data requirements Examples and References: • Qualitycriteria to avoid data bias|



_Table B.2 — Information Item Characteristics_ 

© VDA Quality Management Center 











