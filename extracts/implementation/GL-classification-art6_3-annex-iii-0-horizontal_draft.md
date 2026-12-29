# Draft guidelines on the classification of high-risk AI systems — part 3, Annex III, horizontal issues and the filter of Article 6(3)

> **Draft, not adopted.** Legal basis: Article 6(5) AI Act. Published 19 May 2026; consultation closed on 23 July 2026.
> Source PDF: [`AIO-DRAFT-CLASSIFICATION-3_annex-iii_2026-05-19.pdf`](../../sources/commission/AIO-DRAFT-CLASSIFICATION-3_annex-iii_2026-05-19.pdf) · [publication page](https://digital-strategy.ec.europa.eu/en/library/draft-commission-guidelines-classification-high-risk-ai-systems)
> Working transcription, not an official text; verify against the PDF. The eight areas of section 3 are in separate files, because the document has 148 pages. Rules: [`_TRANSCRIPTION_GUIDE.md`](_TRANSCRIPTION_GUIDE.md).

**Analysis:** [pipeline](../../docs/pipeline.md#awaited) · [high-risk classification](../../docs/provisions/high-risk-classification-and-dates.md)

---

**The areas** (section 3) each have a file: [1 biometrics](GL-classification-art6_3-annex-iii-1-biometrics_draft.md) · [2 critical infrastructure](GL-classification-art6_3-annex-iii-2-critical-infrastructure_draft.md) · [3 education](GL-classification-art6_3-annex-iii-3-education_draft.md) · [4 employment](GL-classification-art6_3-annex-iii-4-employment_draft.md) · [5 essential services](GL-classification-art6_3-annex-iii-5-essential-services_draft.md) · [6 law enforcement](GL-classification-art6_3-annex-iii-6-law-enforcement_draft.md) · [7 migration](GL-classification-art6_3-annex-iii-7-migration_draft.md) · [8 justice democracy](GL-classification-art6_3-annex-iii-8-justice-democracy_draft.md).

*Disclaimer: These Guidelines are still a draft document. They provide clarifications for the classification of AI systems as high-risk pursuant to Article 6 AI Act and a list of practical examples to assist in such classification. The drafts are published for stakeholder feedback to provide input to the Commission before it adopts a finalised version. The Guidelines are presented in a user friendly manner on the AI Act Single Information Platform that allows users to look and search only the area(s) and use cases of interest to them.*

## <a id="sec-i"></a>I. Introduction

[see separated chapters]

## <a id="sec-ii"></a>II. General principles for classification of high-risk AI systems

[see separated chapters]

## <a id="sec-iii"></a>III. High-risk classification according to Article 6(1) and Annex I AI Act

[see separated chapters]

## <a id="sec-iv"></a>IV. High-risk classification according to Article 6(2) and Annex III AI Act

<a id="para-63"></a>(63) Article 6(2) AI Act classifies as high-risk certain stand-alone AI systems that, in view of their intended purpose, are considered to pose a significant risk to health, safety or fundamental rights. This section explains how that classification is structured, including the Annex III areas and the approach for classification, provides clarifications for the certain horizontal concepts and detailed explanations for each of the areas and the exhaustive list of use cases covered with illustrative examples of systems that are high-risk or not.

### <a id="sec-1"></a>1. Rationale, approach

<a id="para-64"></a>(64) Annex III AI Act lists eight broad areas that are particularly susceptible to risks arising in relation to such systems. Those areas are the following:

1. Biometrics;
2. Critical infrastructure;
3. Education and vocational training;
4. Employment, workers’ management and access to self-employment;
5. Access to and enjoyment of essential private services and essential public services and benefits;
6. Law enforcement;
7. Migration, asylum and border control management;
8. Administration of justice and democratic processes.

<a id="para-65"></a>(65) In line with the risk-based approach of the AI Act, only a limited set of AI system use cases falling within those broad areas are classified as high-risk. Those use cases are explicitly listed for each area in Annex III. That list of use cases is exhaustive and can only be modified through the adoption of delegated acts, provided the conditions of Article 7(1) AI Act are fulfilled. This ensures that the rules and safeguards for the classification of AI systems as high-risk under Article 6(2) AI Act are targeted and proportionate, while avoiding unnecessary regulatory burdens for the majority of AI systems falling within the areas listed in Annex III.

<a id="para-66"></a>(66) Article 6(3) AI Act provides a mechanism whereby AI systems that fall within one of the use cases listed in Annex III, but which do not pose significant risks of harm are exempted from high-risk classification (‘the filter mechanism’). The filter mechanism is assessed in Section 2.7. below.

<a id="para-67"></a>(67) Due to the direct and harmonised effects of the AI Act for the placement on the market, putting into service, and use of high-risk AI systems in the Union, the classification of an AI system as high-risk under Article 6(2) will have a uniform effect throughout all Member States. This is without prejudice to national prerogatives in certain areas (e.g., education under Article 165 TFEU).

<a id="para-68"></a>(68) Classifying AI systems as high-risk under Article 6(2) AI Act does not mean that their use is prohibited. Rather, those systems are subject to appropriate requirements to ensure that they perform accurately and as intended, and that risks to health, safety and fundamental rights are properly assessed and mitigated. This approach enables the creation of a single market for trustworthy AI systems in the Union and promotes trust and AI uptake in sensitive areas, where the identified high-risk use cases can lead to serious consequences.

### <a id="sec-2"></a>2. Horizontal issues for Annex III use cases

<a id="para-69"></a>(69) This section provides clarifications on certain horizontal aspects regarding the classification of AI systems as high-risk under Article 6(2) AI Act, which are relevant for all areas and use cases listed in Annex III AI Act.

#### <a id="sec-2-1"></a>2.1. The role of human involvement and high-risk classification

<a id="para-70"></a>(70) To assess whether an AI system qualifies as high-risk under Article 6(2) AI Act, the only relevant determinant is whether the intended purpose of the system includes one of the use cases listed in Annex III AI Act. Since human involvement cannot change the purpose and area in which a system is intended to be used, it has no effect on the classification of the system as high-risk under Article 6(2) AI Act. Rather, human oversight is a prerequisite for compliance with the rules for high-risk AI systems pursuant to Article 14 AI Act and a necessary requirement for systems classified as high-risk.

<a id="para-71"></a>(71) If the intended purpose of an AI system is covered by a use case listed in Annex III AI Act, the provider may exempt the system from high-risk classification pursuant to Article 6(3) AI Act, provided that it can demonstrate that at least one of the four conditions of that provision are met and provided the system does not perform profiling. To determine whether any of those conditions are met, the provider must consider which tasks the system is intended to perform, which again relates to the intended purpose of the system, including its context and the conditions of use (see Section II.2.). The type and degree of human involvement during the deployment of the system may therefore play a role in the classification of an AI system as high-risk, but only to demonstrate that the tasks the system is intended to perform are narrow procedural tasks or preparatory in nature, or that the system is only intended to improve a previously completed human activity. The provider cannot exempt and categorise an AI system as ‘low risk’ simply by adding to it a requirement for human involvement (see in more detail Section 2.7 below).

#### <a id="sec-2-2"></a>2.2. Limitations in some use cases to natural persons

<a id="para-72"></a>(72) Several use cases listed in Annex III AI Act refer to the intended use of an AI system to directly or indirectly evaluate ‘natural persons’ in relation to the specific use case outside the cases prohibited by Article 5(1)(c) AI Act. To determine whether an AI system is intended to be used in such a manner, the provider must assess whether such use is within the intended uses of the system, irrespective of whether the application of the system to natural persons is the sole purpose of the system or only one among several purposes.

<a id="para-73"></a>(73) A ‘natural person’ is distinct from a legal person. The notion of ‘natural person’ also includes, but is not restricted to, consumers. Sole traders, independent professions and other self-employed persons are also considered natural persons in relation to the commercial activity undertaken by those persons. This includes, for example natural persons acting in a professional capacity (consultants, designers, journalists)[^1].

**Example:** A provider develops an AI system which is intended to establish the credit score of an owner of a small business or a company, which is not a legal entity. Such a system is not intended to evaluate a ‘natural person’ when it uses only business or company data.

<a id="para-74"></a>(74) The explicit mention of ‘natural persons’ in certain use cases listed in Annex III AI Act means that an AI system that is intended to be used to evaluate or assess natural persons is in scope, irrespective if it is (also) used to assess legal persons or companies. In contrast, such AI systems that are only intended to be used to assess legal persons or companies, without intending to evaluate natural persons, are outside the scope of those use cases and therefore do not constitute high-risk AI systems.

**Example:** A provider develops an AI system to assess the creditworthiness of companies by evaluating their data, balance sheets and financial statements. So long as the system is not intended to be used to evaluate the personal finances of natural persons, its intended use will not qualify as the evaluation of ‘natural persons’ and it will therefore not be considered high-risk. In addition, also when the owner of a legal entity is assessed for creditworthiness backing a company loan, the owner does not fall under Point 5b), even though they are acting as a natural person, as the primary beneficiary of the credit is the company, not the individual.

#### <a id="sec-2-3"></a>2.3. AI systems as part of complex systems/products and services

<a id="para-75"></a>(75) Where several AI systems form part of a more complex AI system, so that their combined intended purpose or joint outputs materially influence an individual decision, the combined configuration is treated as a single AI system for the purpose of high-risk classification. To avoid circumvention of the high-risk classification rules by system design, split architectures are assessed as a whole. Where the components of an AI system are configured as intended to be used for a use case listed in Annex III AI Act, the combined system will be classified as high-risk pursuant to Article 6(2) AI Act. Even if certain modules on their own may be exempt under Article 6(3) AI Act, these exemptions do not apply if the overall system’s configuration and functioning influence key aspects of the decisions made with the AI system’s support in the context of the high-risk use case. This principle also extends to complex, interconnected setups like agentic AI systems that coordinate and interact through linked actions as long as these linked actions or components serve in conjunction an intended high-risk purpose.

<a id="para-76"></a>(76) By contrast, strictly procedural or preparatory functions of an AI system that are linked to high-risk system remain eligible for exemption from high-risk classification under Article 6(3) AI Act where they are genuinely separable from the AI systemand when they do not structure or feed outputs that materially influence the examination of an individual case (e.g. the examination of an application for essential public benefits). Furthermore, AI-enabled functions and components that are genuinely separable, put into service independently from that system and that do not contribute to a high-risk purpose are out of scope from the high-risk classification.

#### <a id="sec-2-4"></a>2.4. ‘Intended to be used’

<a id="para-77"></a>(77) The AI Act uses the terms ‘intended to be used’ as a requirement for the classification of an AI system as high-risk under the use cases listed in Annex III AI Act (with exceptions in point 1(a) and point 5(d) Annex III AI Act). Such intended use is identical to the intended purpose of the system as defined by the provider (see Section II.2. above). If the intended purpose does not encompass one of the use cases listed in Annex III AI Act, the system is not ‘intended to be used’ for such a use case and therefore cannot be classified as high-risk pursuant to Article 6(2) AI Act.

<a id="para-78"></a>(78) Moreover, to be classified as high-risk pursuant to Article 6(2) AI Act, it is not necessary for the AI system to be actually in use. Instead, the provider must assess the intended use of the system before placing it on the EU market or putting it into service. It is at that moment that the AI system, if it is high-risk, must be in conformity with the requirements for high-risk systems and that the provider of the system must meet the obligations for such systems.

#### <a id="sec-2-5"></a>2.5. ‘On behalf of’

<a id="para-79"></a>(79) The use cases listed in Annex III that concern the use of an AI system by public authorities consistently use the terms ‘on behalf of’ or ‘or on [their] behalf’ to cover AI systems that are intended for use not only by the public authorities themselves, but also by third parties (i.e. private entities) where a public authority outsources activities to those entities falling within those use cases.

<a id="para-80"></a>(80) The use of those terms is meant to avoid circumvention of the high-risk classification in cases where an AI system is marketed only to certain natural or legal persons, while the risk of the system for fundamental rights is the same as that where public authorities are involved, because the activity is performed on behalf of the public authority.

<a id="para-81"></a>(81) A third-party/private entity will be considered to act ‘on behalf of’ a public authority if the public authority delegates the performance of certain activities (or parts of those activities) to that party/entity or that authority has requested the party/entity to support such activities in specific cases. A third-party/private entity will not be considered to act ‘on behalf of’ a public authority if the private entity acts on its own behalf, either on a voluntary basis or to comply with a legal obligation.

**Example:** An accounting firm that deploys an AI system that detects money laundering to comply with its obligations under EU anti-money laundering legislation will not be considered to act on behalf of law enforcement authorities, but on its own behalf, so that the system will not be classified as high-risk in the area of law enforcement listed in point 6 of Annex III AI Act.

#### <a id="sec-2-6"></a>2.6. ‘In so far as their use is permitted under relevant Union or national law’

<a id="para-82"></a>(82) As the terms ‘in so far as their use is permitted under relevant Union or national law’ used in points 1, 6 and 7 of Annex III AI Act suggest, the fact that an AI system falls within one of the use cases listed in those points does not necessarily mean that the system can be lawfully used in those cases. As stated in recital 63 AI Act, any such use may occur solely in accordance with the applicable requirements resulting from the Charter of Fundamental Right (‘the Charter’) and from the applicable acts of secondary Union law and national law.

<a id="para-83"></a>(83) In addition to the prohibitions, the use of an AI system may also be restricted by other provisions of Union law or national law. This is also consistent with Article 2(9) AI Act, which states that the AI Act applies ‘without prejudice’ to the rules laid down by other Union legal acts related to consumer protection,product safety and data protection.

#### <a id="sec-2-7"></a>2.7. ‘Filter’ to exempt AI systems from being high-risk according to Article 6(3)

<a id="para-84"></a>(84) Article 6(3) AI Act allows providers of AI systems listed in Annex III AI Act to exempt those systems from high-risk classification, even though the conditions for such classification have been met based on the intended purpose of the system. This ‘filter mechanism’ ensures case-specific proportionality in the classification of high-risk AI systems.

<a id="para-85"></a>(85) The filter mechanism can be applied where an AI system meets one of the conditions set out in points (a) to (d) of Article 6(3) AI Act. The article and Recital 53 explain the reasoning behind the filter mechanism, notably that if one of the aforementioned conditions is fulfilled, the AI system typically does not materially influence the outcome of decision-making by the system and therefore does not lead to a significant risk of harm.

##### <a id="sec-2-7-1"></a>2.7.1. Conditions for the ‘filter’ to apply

<a id="para-86"></a>(86) According to Article 6(3) AI Act, a provider of an AI system that would normally classify as high-risk pursuant to Article 6(2) AI Act may exempt that system from high-risk classification if any of the following conditions are met:

- (a) The AI system is intended to perform a narrow procedural task;
- (b) The AI system is intended to improve the result of a previously completed human activity;
- (c) The AI system is intended to detect decision-making patterns or deviations from prior decision-making patterns and is not meant to replace or influence the previously completed human assessment, without proper human review; or
- (d) The AI system is intended to perform a preparatory task to an assessment relevant for the purposes of the use cases listed in Annex III AI Act.

<a id="para-87"></a>(87) First, it is important to clarify that the filter mechanism applies only to AI systems that would normally be classified as high-risk pursuant to Article 6(2) AI Act. It does not apply to AI systems that classify as high-risk pursuant to Article 6(1) AI Act.

<a id="para-88"></a>(88) Second, the conditions listed in Article 6(3) AI Act are exhaustive, but alternative. Consequently, if the AI system falls within at least one of the conditions, it may be deemed not to pose significant risk of harm to the health, safety or fundamental rights of natural persons despite the fact that certain risks might remain. There is no separate or independent assessment to determine whether the AI system poses a significant or any risk of harm besides those conditions. Whether an AI system may benefit from the filter mechanisms in Article 6(3) AI Act depends on a self-assessment by the provider. These conditions are explained in more detail in the subsections below. As Article 6(3) represents an exception from rules aimed at (among others) protecting fundamental rights, the conditions must be interpreted narrowly. The conditions for the filter must also be interpreted in the light of the first sub-paragraph of Article 6(3) AI Act that the system should not materially influence the outcome of the decision.

<a id="para-89"></a>(89) Third, the third sub-paragraph of Article 6(3) AI Act provides that an AI system referred to in Annex III shall always be classified as high-risk where the system performs profiling within the meaning of Article 4(4) of Regulation (EU) 2016/679[^2] or Article3(4) of Directive (EU) 2016/680[^3] or Article 3(5) of Regulation (EU) 2018/1725[^4] (see more on profiling in Section 2.7.3 below).

<a id="para-90"></a>(90) Additionally, even if an AI system fulfils one of the conditions for the filter mechanism (for example, performs a narrow procedural task), such a system cannot benefit from that mechanism and will still be classified as high-risk if it forms part of a complex system where its combined intended purpose or joint outputs materially influence an individual decision within a high-risk use case or where the AI system is part of complex interconnected systems, such as agentic AI systems (see para. 72 above).

###### <a id="sec-2-7-1-a"></a>a) Narrow procedural task

<a id="para-91"></a>(91) Point (a) of Article 6(3) AI Act lists as the first condition under which the filter mechanism may apply that an AI system is intended to perform a narrow procedural task. As clarified in Recital 53 AI Act, such a system is considered to pose only limited risks. That recital lists as examples of such systems ‘*an AI system that transforms unstructured data into structured data, an AI system that classifies incoming documents into categories or an AI system that is used to detect duplicates*’.

<a id="para-92"></a>(92) This condition may therefore cover AI systems that are intended to categorise, change the format, structure or presentation of data, or change its metadata.

For example, an AI system performs a narrow procedural task when it sorts incoming applications for admission to school or university according to the grade or educational level applied for. Such systems may categorise applications into predefined categories (e.g. primary, secondary, high school or specific grades) based on information provided in the application, without evaluating applicants’ suitability or making admission decisions.

<a id="para-93"></a>(93) However, this condition does not apply to all categorisation systems. In particular, AI systems that perform a value judgement of data relevant for decision-making, for example categorisation of input data as ‘useful’ or ‘less useful’ for the human assessment, or attributing a score or ranking to input data, are likely to have a broader impact on the assessment process and will therefore not be considered to perform only a ‘narrow procedural task’.

For example, an AI system used in the context of migration, border control and management that performs narrow procedural tasks, such as scanning each submitted visa file, converting scanned documents into text for indexing, automatically filing items into fixed, predefined folders such as ‘identity documents’, ‘travel itinerary’, ‘supporting evidence’, and ‘translations’, and detecting exact duplicate attachments and marking them as duplicates, could benefit from the filter mechanism, provided it does not rank in a manner that evaluates, filter out or hide documents, does not label any material as ‘useful’ or ‘less useful’, and does not suggest next steps or credibility assessments.

In a similar scenario, an AI system that is used to detect and flag incomplete forms to initiate their return to the applicant to be completed correctly could be classified as a narrow procedural task and benefit from the filter mechanism.

###### <a id="sec-2-7-1-b"></a>b) Improves the result of a previously completed human activity

<a id="para-94"></a>(94) Point (b) of Article 6(3) AI Act lists the second condition under which the filter mechanism may apply, which is that the AI system is intended to improve the result of a previously completed human activity. Several cumulative elements must be present for this condition to apply:

- a human activity has been completed (e.g., human assessments or decisions);
- the completion of the activity led to a result; and
- the result is improved by the AI system (e.g., adjusted to achieve more clarity without changing the outcome or conclusion, etc.).

<a id="para-95"></a>(95) The fact that the human activity should be completed, and that the completion should lead to a result, means that the AI system should not replace, nor autonomously perform, the human activity. Recital 53 AI Act specifies that such an AI system ‘*provides only an additional layer to a human activity with consequently lowered risk*’, referencing as an example an AI system that is applied ex post to improve a previously drafted text.

<a id="para-96"></a>(96) The notion ‘improve’ in this context means that the application of the AI system may lead to changes, but these changes should not revert or lead to a full revision or replacement of the previously completed human activity. The EU legislature deliberately chose the formulation ‘improve’, rather than ‘review’, to make this distinction and to highlight that the AI system must not be intended to provide a materially different result to the one previously performed by a human activity, but to verify or refine that activity. Any improvement introduced by the AI system should not change the rights, protection, legal or economic position of the persons who may be impacted by the system’s output or by decisions taken on the basis of that output.

For example, if an AI system checks a decision, plan, or construction made by a human and provides a substantially different solution, this would not be considered ‘improving’ a previously completed human activity within the meaning of Article 6(3)(b) AI Act, since it is not limited to refining or enhancing the outcome of that activity.

By contrast, examples of AI systems that serve auxiliary improvement functions include systems that flag errors or contradictions in finalized human work that perform a quality-assurance function; systems that map conclusions to evidentiary records to strengthen the traceability of a decision without substituting the human judgment; systems that convert human-validated content for interoperability or accessibility purposes that transform but do not replace human output.

###### <a id="sec-2-7-1-c"></a>c) Detect decision-making patterns or deviations

<a id="para-97"></a>(97) Point (c) of Article 6(3) AI Act lists the third condition under which the filter mechanism may apply, which is that the AI system is intended to detect decision-making patterns or deviations from prior decision-making patterns and is not meant to replace or influence the previously completed human assessment. Recital 53 lists as an example of such an AI system a system that is applied to detect inconsistencies or anomalies in the grading pattern of a teacher.

<a id="para-98"></a>(98) The notion ‘decision-making pattern’ should be interpreted narrowly. Decision-making patterns are patterns or trends derived from past data that predict or analyse how decisions are taken over time on a specific subject matter.

<a id="para-99"></a>(99) Unlike the other conditions, which exclude AI systems from high-risk classification only if the system is restricted to procedural or preparatory tasks or improvements, the scenario listed in point (c) of Article 6(3) AI Act allows for a more substantive role for the system in the assessment process. In particular, it allows the AI system to compare the said human assessment with previous decisions and to potentially use this comparison to inform a human review that influences or replaces the previously completed human assessment. However, this impact is limited in three ways.

<a id="para-100"></a>(100) First, the human assessment must have been completed, meaning that all necessary steps in the evaluation process must have been taken.

<a id="para-101"></a>(101) Second, the AI system can only perform an ex-post comparative assessment, which involves determining whether a current decision aligns with previous patterns or decisions. It must not infer relevant criteria from previous decisions and propose a new assessment based on those criteria.

<a id="para-102"></a>(102) Third, the AI system must not be intended to be used to replace or influence the previously completed human assessment without proper human review. ‘Proper’ means that the human review applied after the AI system’s assessment should be meaningful and comprehensive, and it should consider, together with the result provided by the AI system, the various elements taken into account during the previously completed human assessment. Therefore, the output of the system can highlight discrepancies with previously made decisions, but cannot modify the input or alter the underlying reasoning. In order to allow proper human review, the system should not only flag, but also provide information on the discrepancies. It should however merely inform (e.g. through analytical tools used for quality assurance and statistics) and not replace the human assessment.

**Example:** An AI system intended to analyse past eligibility checks completed by public administrators in the public administration in order to detect decision-making patterns or deviations for quality-assurance and reporting, without proposing outcomes on live cases or evaluating the performance of staff members, e.g., in the context of the annual appraisal.

**Assessment:** If the system is intended to be used after the officials in the public administration have made their assessments, the system could be relevant for exemption pursuant to point (c) of Article 6(3) AI Act and does not constitute profiling. The comparison done by the system would allow the public administrator to detect divergences identified by the system from past decision-making patterns in similar cases, as well as all the elements and the evidence taken into consideration when the first assessment was made. The assessor or a quality assistance control will have the role to decide after proper human review whether the identified discrepancies are relevant or not for the completed assessment.

###### <a id="sec-2-7-1-d"></a>d) Preparatory task

<a id="para-103"></a>(103) Point (d) of Article 6(3) AI Act lists the fourth condition under which the filter mechanism applies, which is that the AI system is intended to perform a preparatory task to an assessment relevant for the purposes of the use cases listed in Annex III.

<a id="para-104"></a>(104) The notion ‘preparatory’ in point (d) of Article 6(3) AI Act refers to tasks that occur prior to the actual assessment process. This specification is important, since it differentiates the preparatory task exemption in point (d) from the narrow procedural task exemption in point (a) of Article 6(3) AI Act, which can occur during the assessment process so long as it is clearly defined and limited in scope. At the same time, if the narrow procedural task occurs prior to the assessment and is preparatory in nature, both points in letters a) and d) may apply.

<a id="para-105"></a>(105) As specified in Recital 53 AI Act, the preparatory nature of the task should be such that the ‘*possible impact of the output of the system [is] very low in terms of representing a risk for the assessment to follow*’. This aligns to the objectives of Article 6(3) AI Act, which sets out the conditions under which AI systems should not be considered to lead to a significant risk of harm, in particular because they do not materially influence the decision-making. Recital 53 AI Act specifies that an AI system that does not materially influence the outcome of decision-making should be understood as an AI system that does not have an impact on the substance, and thereby the outcome, of decision-making, whether human or automated.

<a id="para-106"></a>(106) Recital 53 AI Act provides as examples AI systems performing preparatory tasks such as indexing, searching, processing, and linking. Such tasks add structure to the inputs that will be used in the later assessment producing an outcome, but they do not provide themselves an assessment leading to an outcome.

<a id="para-107"></a>(107) The decisive factor in determining whether a task is ‘preparatory’ is the task’s role in the decision-making process and proximity to the final human decision. If a task is deemed preparatory, the filter mechanism in point (d) of Article 6(3) AI Act may be applicable, regardless of the specific field in which the system will be used.

<a id="para-108"></a>(108) If an AI system’s output is intended to inform a human operator’s assessment, it may be considered to perform a preparatory task only if the system’s output is a general input or factor, for example supplementary information that supports an operator’s decision-making process. Where the AI system is intended to produce a specific recommendation or evaluation of the case, it plays a decisive role in the assessment or the decision and can therefore not be considered to perform a preparatory task within the meaning of point (d) of Article 6(3) AI Act.

**Example:** An AI system is intended to be used for assessing data relevant to a decision (e.g. in relation to public benefits) and provides a human operator with references to the relevant legal provisions, information on jurisdiction, and possibly existing internal guidelines relevant to the decision-making process.

**Assessment:** The tasks performed by the system could be considered as preparatory within the meaning of point (d) of Article 6(3) AI Act, since they neither analyse nor evaluate the concrete cases at hand and do not produce an output that materially influences the decision. Rather, the system references general information as a supplementary information for the human assessor to consider in his or her decision.

##### <a id="sec-2-7-2"></a>2.7.2. Exception for profiling

<a id="para-109"></a>(109) Article 6(3) AI Act provides that the filter mechanism may not be applied where an AI system performs profiling of natural persons. Article 3(52) AI Act defines the notion of profiling by cross-referring to Article 4(4) GDPR.

<a id="para-110"></a>(110) Pursuant to that provision, profiling is to be understood as any automated form of processing, which is carried out on personal data with the objective to ‘evaluate certain personal aspects’ relating to a natural person[^5]. That definition consists of three cumulative elements:

- (i) there must be an automated form of processing;
- (ii) which is carried out on personal data; and
- (iii) the objective of which must be to evaluate personal aspects relating to a natural person.

<a id="para-111"></a>(111) It is only if all three conditions are fulfilled that an AI system classified as high-risk pursuant to Article 6(2) AI Act does not benefit from the exemptions listed in Article 6(3) AI Act. While the element of automated processing will always be fulfilled with regard to AI systems, providers must determine whether the data input of the system includes personal data and whether the system is intended to be used to evaluate personal aspects relating to a natural person. Such an evaluation is normally conducted with the purpose of analysing or predicting personal aspects, for instance concerning that natural person’s performance at work, economic situation, health, personal preferences, interests, reliability, behaviour, location or movements. In other words, profiling means the use of information about an individual (or group of individuals) and evaluating their characteristics or behaviour patterns in order to place them into a certain category or group, in particular to analyse, infer or make predictions about, for example, their ability to perform a task, interests, or likely behaviour[^6].

For example, AI system used by customs authorities to assess the risk of goods entering the EU for not complying with legislation applicable at the border on the basis of information about the economic operators related to goods (e.g. container number, description of goods, routing, transport, payment method). The processing is not evaluating personal aspects of a natural person, but assesses the risk of non-compliant consignments, hence such evaluation would not amount to profiling.

<a id="para-112"></a>(112) Where the personal data are not used to perform an evaluation of personal characteristics (which must always include a form of prediction, assessment or judgement) that evaluation will not constitute profiling[^7]. For instance, a simple classification of individuals based on personal characteristics such as their age, sex, and height does not necessarily lead to profiling. Whether an evaluation includes predictions or the drawing of conclusions will depend on the purpose of the classification[^8].

**Example:** An AI system is intended to be used in the context offor th recruitment of employees. The system is used to identify deviations from previous recruitment decision-making patterns before recruitment is completed (to detect potential inconsistencies and deviations from corporate recruitment policies), while evaluating the personal characteristics of the recruiters conducting the job interviews.

**Assessment:** The evaluation of the recruiter’s decisions and their personal characteristics to analyse possible deviations from previous decision-making patterns constitutes profiling. While the use of the system could fall under point (c) of Article 6(3) AI Act, the fact that the system also involves the processing of personal data to profile recruiters means that the filter mechanism listed in that provision is not applicable.

##### <a id="sec-2-7-3"></a>2.7.3. Self-assessment by the provider, registration and monitoring of systems benefitting from the filter mechanism

<a id="para-113"></a>(113) Whether an AI system may benefit from the filter mechanisms in Article 6(3) AI Act depends on a self-assessment by the provider.

<a id="para-114"></a>(114) The consequence of applying the filter mechanism is that the AI system should not be classified as high-risk and therefore that neither the obligations for providers nor for deployers set out in Chapter III of the AI Act apply in relation to that system. However, Article 6(4) AI Act sets out specific obligations for providers of such AI systems, which are:

- (i) to document the assessment before the AI system is placed on the market or put into service, and
- (ii) to register the AI system in the EU database established pursuant to Article 71 AI Act, which is intended to ensure the traceability of exempted AI systems.

<a id="para-115"></a>(115) The assessment should contain:

- (i) a description of the intended purpose of the AI system;
- (ii) a description why the system qualifies as high-risk pursuant to Article 6(2) AI Act;
- (iii) a description which condition or conditions listed under Article 6(3) AI Act are considered to apply and why;
- (iv) a description why the system does not perform profiling, in which case the filter mechanism of Article 6(3) AI Act should not be applied.

<a id="para-116"></a>(116) The assessment should be recorded in a way that it can be made available at any time upon the request of a market surveillance authority. Deployers procuring AI systems are encouraged to verify the use of the exception in the EU database under Article 71 for their due diligence purposes.

##### <a id="sec-2-7-4"></a>2.7.4. Protection against circumvention

<a id="para-117"></a>(117) The AI Act sets out several safeguards against the misapplication of the filter mechanism in Article 6(3) AI Act. According to Article 80 AI Act, market surveillance authorities may carry out evaluations of AI systems in respect of their classification as high-risk, request the provider of the system to bring that system into compliance with the high-risk requirements of the AI Act, and request the provider of the system to take corrective actions. Where the market surveillance authority finds that an AI system was misclassified as non-high risk to circumvent the application of the high-risk requirements and obligations in the AI Act, it is also empowered to impose penalties on the provider pursuant to Article 99 AI Act.

### <a id="sec-3"></a>3. High-risk AI systems in the areas listed in Annex III

<a id="para-118"></a>(118) This Section examines all high-risk use cases under each of the eight areas listed in Annex III AI Act and provides examples of AI systems that fall within or outside the scope of those use cases or that may be exempted under the filter mechanism of Article 6(3) AI Act, even if they fall within one of those use cases.

## <a id="sec-v"></a>V. Entry into application of the rules for high-risk AI systems

[see separated chapters]

## <a id="sec-vi"></a>VI. Review and update of the high-risk use cases and the Commission guidelines

[see separated chapters]

## Footnotes

[^1]: Para. 216 of the Commission Guidelines on prohibited artificial intelligence practices established by Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence and amending Regulations (EC) No 300/2008, (EU) No 167/2013, (EU) No 168/2013, (EU) 2018/858, (EU) 2018/1139 and (EU) 2019/2144 and Directives 2014/90/EU, (EU) 2016/797 and (EU) 2020/1828 (Artificial Intelligence Act), Text with EEA relevance, (OJ L, 2024/1689, 12.7.2024).
[^2]: Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data, and repealing Directive 95/46/EC, (OJ L119/1, 4.5.2016).
[^3]: Directive (EU) 2016/680 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data by competent authorities for the purposes of the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, and on the free movement of such data, and repealing Council Framework Decision 2008/977/JHA. (OJ L119/89, 4.5.2016).
[^4]: Regulation (EU) 2018/1725 of the European Parliament and of the Council of 23 October 2018 on the protection of natural persons with regard to the processing of personal data by the Union institutions, bodies, offices and agencies, and on the free movement of such data, and repealing Regulation (EC) No 45/2001 and Decision No 1247/2002/EC (OJ L295/39, 21.11.2018).
[^5]: See also Article 29, Data Protection Working Party, Guidelines on Automated individual decision-making and Profiling for the purposes of Regulation 2016/679, WP251 rev.01, 6.2.2018, p. 6 and 7, endorsed by the European Data Protection Board (EDPB).
[^6]: Para. 154 of the Commission Guidelines on prohibited artificial intelligence practices established by Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence and amending Regulations (EC) No 300/2008, (EU) No 167/2013, (EU) No 168/2013, (EU) 2018/858, (EU) 2018/1139 and (EU) 2019/2144 and Directives 2014/90/EU, (EU) 2016/797 and (EU) 2020/1828 (Artificial Intelligence Act), Text with EEA relevance (OJ L, 2024/1689).
[^7]: See also Article 29 Data Protection Working Party, Guidelines on Automated individual decision-making and Profiling for the purposes of Regulation 2016/679, p. 6-7, endorsed by the EDPB.
[^8]: Article 29 Data Protection Working Party, Guidelines on Automated individual decision-making and Profiling for the purposes of Regulation 2016/679, p. 6-7, endorsed by the EDPB.
