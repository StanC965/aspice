# **Annex C Key concepts** 

The following sections describe the key concepts that have been introduced in the Automotive SPICE<sup>®</sup> PRM resp. PAM 3.1. They relate to the terminology described in section 1.2. 

## **Annex C.1 The "Plug-in" concept** 

The following figure shows the basic principle of the "plug-in" concept. The top-level comprises all system engineering processes organized in a system "V". Depending on the product to be developed the corresponding engineering disciplines with their domain-specific processes (e.g., hardware engineering HWE or software engineering SWE) can be added to the assessment scope. All other processes such as management processes and supporting processes are domain-independent and are therefore designed in a way that they can be applied to both the system level and the domain levels. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0153-06.png)


<!-- Start of picture text -->
SYS.1 SYS.2 SYS.5 SYS.3 SYS.4 HWE.1 HWE.4 SWE.1 SWE.6 Domain specific HWE.2 HWE.3 SWE.2 SWE.5 PAM extension SWE.3 SWE.4 Automotive SPICE 4.0 PRM/PAM SYS : System engineering SWE : Software engineering HWE : Hardware engineering Examplary processes for other domains, neither developed by VDA nor part of Automotive SPICE PRM/PAM System level MAN.3 ACQ.4 SUP.1 SUP.8 SUP.9 SUP.10 Domain level <!-- End of picture text -->

_Figure 5 — Annex C.1: The "Plug-in" concept_ 

> © VDA Quality Management Center 











## **Annex C.2 Integration of Machine Learning Engineering Processes** 

The following figure shows how the Machine Learning Engineering Processes are integrated within the engineering V-Cycle perspective. Usually, the MLE “Machine Learning Engineering” processes are used in a highly iterative way. 

Within the Software Architecture software elements shall be identified which need to be developed with machine learning. For these ML-based software elements the MLE processes apply, for other software components SWE.3 “Software Detailed Design & Unit Construction” and SWE.4 “Software Unit Verification” applies. After the successful testing of the ML-based software elements they need to be integrated with the other software components by applying SWE.5 “Software Integration & Integration Test”. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0154-05.png)


_Figure 6 — Annex C.3: Integration of MLE Processes_ 

The second figure shows the interdependencies within the MLE “Machine Learning Engineering” process group and to the SUP.11 “Machine Learning Data Management”. 

With MLE.1 “Machine Learning Requirements Analysis”, machine learning related Software requirements allocated to the ML-based software elements need to be refined into a set of ML requirements. These requirements must contain ML data requirements which are input for the SUP.11 “Machine Learning Data Management” and other ML requirements which are input for the other MLE “Machine Learning Engineering” processes. 

By applying the SUP.11 “Machine Learning Data Management” process ML data with assured quality and integrity, which fulfill the ML data requirements, are collected, processed, and made available to all affected parties. 

The other ML requirements should be used within the MLE.2 “Machine Learning Architecture” process to develop an ML architecture supporting training and deployment. Therefore, the ML architecture must contain all necessary ML architectural elements like hyperparameter ranges and initial values, details of the ML model, and possible other software parts which are necessary for MLE.3 “Machine Learning Training”. These other software parts should be developed according to SWE.3 “Software Detailed Design & Unit Construction” and SWE.4 “Software Unit Verification”. 

> © VDA Quality Management Center 











Performing MLE.3 “Machine Learning Training” should start with specifying an ML training and validation approach. Based on this approach a training and validation dataset need to be created from the ML data pool provided by SUP.11 “Machine Learning Data Management” which is then used iteratively to optimize the ML model weights and hyperparameter values. When training exit criteria are reached the trained model should be agreed and communicated to all affected parties. 

MLE.4 “Machine Learning Model Testing” focuses on testing the agreed trained model to ensure compliance with the ML requirements. Therefore, an ML test approach needs to be specified and an ML test dataset must be created from the provided ML data pool. 

The ML test approach defines besides other details the distribution of data characteristics (e.g., gender, weather conditions, street conditions within the ODD) defined by ML requirements. The test dataset contains different test scenarios applying the required distribution of data characteristics, e.g., driving during rain on a gravel road. 

After successful testing the trained model, a deployed model is derived and tested as well. The deployed model will be integrated into the target system and may differ from the trained model which often requires powerful hardware and uses interpretative languages. Finally, the agreed test results and the deployed model must be communicated to all affected parties, so that the deployed model can be integrated with the other software units by applying SWE.5 “Software Integration and Integration Test”. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0155-06.png)


_Figure 7 — Annex C.3: Interdependencies within MLE and SUP.11_ 

© VDA Quality Management Center 











## **Annex C.3 Example of an ML Architecture** 

The following figure shows an example of an ML architecture, describing the overall structure of the ML-based software element and the interfaces within the ML-based software element and to other software elements. The ML architecture typically consists of an ML model and other ML architectural elements, which are other (classical) software components developed according to SWE.3 “Software Detailed Design & Unit Construction” and SWE.4 “Software Unit Verification” and provided to train, deploy and test the ML model. Furthermore, the ML architecture describes details of the ML model like used layers, activation functions, loss function, and backpropagation. 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0156-04.png)


<!-- Start of picture text -->
ML architecture ML model Preprocessing  Postprocessing component(s)  component(s) (classical software) Loss  (classical software) - vectorization function - interpretation Output - normalization - monitoring - data augmentation - robustification approaches Backpropagation = Interfaces = ML Architectural Element = Details of the ML Model 1 Layer  Layer … k Layer <!-- End of picture text -->

_Figure 8 — Annex C.4: Example of an ML Architecture_ 

During training, hyperparameters defining the ML model will be tuned therefore it is recommended to define ranges of hyperparameter values and initial values for training start are defined. Because developing an ML-based software element is highly iterative, changes in the ML architecture might come up. 

Furthermore, the ML architecture used for training can differ from the architecture of the deployed model, which will be integrated with the other software elements, these differences are part of the ML architecture as well. 

© VDA Quality Management Center 











**Annex C.4 Traceability and consistency** 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0157-03.png)


_Figure 9 — Annex C.4: Consistency and traceability between system and software information items_ 


![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0157-05.png)


_Figure 10 — Annex C.4: Consistency and traceability between system and hardware information items_ 

> © VDA Quality Management Center 












![](images/Automotive-SPICE-PRM-PAM-v41.pdf-0158-02.png)


<!-- Start of picture text -->
SW requirements SW architecture MLE.1 BP5 MLE.1 BP5 MLE.4 BP6 MLE.4 BP6 ML test approach ML test results ML requirements ML data MLE.4 BP6 requirements ML test data set MLE.2 BP6 ML architecture  MLE.3 BP4 bidirectional traceability ML training and Consistency and bidirectional traceability validation data set <!-- End of picture text -->

_Figure 11 — Annex C.4: Consistency and traceability between ML work products_ 

© VDA Quality Management Center 











