---
title: The Art of Thinking: From the Human Mind to Language Models
date: 2026-12-20
slug: the-art-of-thinking
summary: Exploring what prediction, attention, memory and perceptual learning in human cognition might teach us about the next generation of AI systems.
tags: Artificial Intelligence, Cognition, Systems
cover: cognition/mind-and-model.svg
---
![An intertwined network of biological-inspired connections and computational nodes.](../../assets/cognition/mind-and-model.svg)

Have you ever been in a conversation where you knew what the other person was going to say even before they finished their sentence? At times, we are so convinced of what they are going to say that we end up completing the sentence for them!

Try reading this sentence: "It started pouring heavily, so I opened my..." Chances are that the word umbrella already occurred to you. But what if I complete the sentence with "weather app to check how long the rain would last"? We anticipate what we might encounter and revise our interpretation as more information becomes available.

Interestingly, predicting what comes next is also at the heart of the large language models (LLMs) that we design today. How much of a resemblance does this have to the way we think?

# Learning to anticipate

In a typical autoregressive language model, a piece of text is broken down into smaller units called tokens. The model estimates a probability distribution over the next token based on the preceding ones. It can generate a token, append it to the input and repeat the process to construct an entire paragraph. During pretraining, the error between its predicted distribution and the observed next token guides the optimization of its parameters.

![Prediction in language: the same context can support several plausible continuations. This is a conceptual illustration, not measured model probabilities.](../../assets/cognition/prediction.svg)

What is particularly interesting is that there is experimental evidence for a parallel in the human brain. In a 2022 study published in Nature Neuroscience, researchers recorded brain activity from nine participants as they listened to a podcast. Their findings suggest that the brain anticipates upcoming words, responds to unexpected words and represents words in ways that depend on context, with parallels to deep language models. [1](#ref-1)

This does not necessarily mean that our brains work by minimizing the same mathematical objective as an LLM. The study concerns language processing, not all of cognition. But it makes one wonder how a relatively simple principle of prediction can give rise to sophisticated behavior.

# What are we paying attention to?

Imagine trying to have a conversation with a friend in a crowded railway station. There are announcements, hundreds of people talking and probably a train pulling into the station. Yet, much of the time, you can direct your attention to what your friend is saying. If you hear your name being called from elsewhere, your attention may suddenly shift.

The ability to make selective use of information is equally interesting from a computational standpoint. In 2017, the paper Attention Is All You Need introduced the Transformer architecture [2](#ref-2), which subsequently became the foundation of many of the language models we use today.

Consider the word "bank" in the two phrases "I stood by the river bank" and "I applied for a loan at the bank". The word is the same but its context is not. Through self-attention, a Transformer forms weighted combinations of information from token representations. Across its layers, it can develop substantially different contextual representations of the same word.

![Contextual representation: river and loan provide different clues to the meaning of bank. Lines illustrate contextual associations, not actual attention weights.](../../assets/cognition/attention.svg)

While we can redirect our attention based on our surroundings, intentions and sensory inputs, a Transformer's attention mechanism is a mathematical operation on representations. Its name is suggestive, but it is not in itself a biological explanation of human attention.

# Where does all this information reside?

If someone asks you to remember a phone number, you may be able to hold it in your mind long enough to dial it. Ask yourself for that same number a week later and things might get a little tricky! Remembering a concept that you have studied and used over many years is quite a different experience.

Cognitive scientists use the concept of working memory to describe the temporary retention and manipulation of information needed for an ongoing task. [3](#ref-3)

In an LLM-based system, I find it useful to think about information in three different ways. Firstly, there is the knowledge acquired during training, distributed across the numerical parameters of the model. Secondly, there is the information available in its present context. A model can use a newly supplied definition without another round of training. Lastly, there is information stored in external systems that can be retrieved when needed. Retrieval-augmented generation (RAG), for instance, conditions a model's response on material retrieved from an external collection. [4](#ref-4)

![Three ways an LLM-based system accesses information: trained parameters, current context and retrieved external material. These are functional analogies, not biological equivalents.](../../assets/cognition/memory.svg)

From a systems engineering standpoint, this presents an interesting problem. Increasing the context length allows us to feed more information into the model, but does that necessarily make the model better at utilizing the right information? Researchers investigating long-context models found that performance could deteriorate when the relevant information was placed in the middle of the input. [5](#ref-5) There is also a hardware cost: in conventional Transformer inference, the key-value (KV) cache grows as the sequence gets longer.

An experiment I would like to explore is to build a small Q&A system and vary the location of the information necessary to answer a question. We could compare a long-context system against one that retrieves just the relevant material, measuring answer accuracy, latency and peak memory consumption. This would help us understand when an expanded context is worth its computational cost, and when a more selective approach is preferable.

# Can perception be trained?

Our ability to remember something is quite different from our ability to perceive it. In 1885, German psychologist Hermann Ebbinghaus demonstrated that even meaningless sequences of syllables could be memorized through repetition. [6](#ref-6) But remembering a sequence of letters does not necessarily equip us with an understanding of what it represents. While memory allows us to retain and recall information, perception enables us to interpret sensory information in the context of our experiences.

Consider two individuals looking at the same waveform on an oscilloscope, one an experienced engineer and the other a beginner. While both receive essentially the same visual information, the experienced engineer may immediately recognize a brief deviation from the expected signal that the beginner fails to notice. Through experience, we can develop the ability to distinguish patterns that were previously difficult to differentiate.

![Two views of an identical illustrative waveform. The second emphasizes a brief ringing transient after a transition, an example of a feature an experienced observer might notice.](../../assets/cognition/perception.svg)

In cognitive science, this phenomenon is known as perceptual learning. In a 1998 review, Robert Goldstone discusses how experience can alter which features we attend to, how readily we distinguish similar stimuli, and how we group multiple features into meaningful units. [7](#ref-7)

Researchers József Fiser and Richard Aslin demonstrated in 2002 that humans could also learn statistical relationships between sequentially presented visual shapes without explicit instructions. Participants became sensitive to recurring temporal patterns during passive viewing. [8](#ref-8) This bears an interesting resemblance to self-supervised learning, where a model acquires representations from structure in the training data itself.

We are already exploring some of these possibilities through multimodal AI. CLIP, for instance, learns associations between visual content and its linguistic descriptions by training on image-text pairs. [9](#ref-9) Embodied language models such as PaLM-E incorporate visual observations and other sensor-derived information into language processing and robotic planning. [10](#ref-10) And the V-JEPA 2 study explores learning representations from video and predicting the effects of actions for robotic planning. [11](#ref-11)

What I find especially interesting here is the role of experience in determining what information becomes meaningful for a task. Simply exposing a model to an image does not ensure that it can identify the feature that matters, particularly when the environment changes.

# Do we think in words?

If you close your eyes and try to imagine the layout of your home, do you first need to construct a verbal description of it? Probably not. A person can recognize a familiar face, navigate a room or visualize the motion of a mechanical assembly without necessarily putting the experience into words.

In a 2024 perspective published in Nature, researchers drew on neuroscience and related disciplines to argue that language is primarily a means of communication and is not a prerequisite for complex thought. [12](#ref-12)

A model that has read extensively about a bicycle might generate a convincing description of how to ride one. But a child learning to ride a bicycle has access to something else: the sensations of motion and balance, the consequences of each adjustment and the opportunity to try again.

![Learning about motion from descriptive language versus acquiring information through an observation, action and feedback loop. The two routes can complement each other.](../../assets/cognition/experience.svg)

A text-only training process does not offer this same kind of experience. The distinction between linguistic patterns and the meaning they communicate is also central to an ongoing debate in AI research. [13, 14]

I would not dismiss a language model's ability to develop useful representations simply because it acquires them differently. Language contains an enormous amount of accumulated human experience. The question is whether giving a model additional ways of observing and interacting with the world can help it apply what it learns in language to situations it has never encountered before.

# What can we take away from human cognition?

Perhaps the most interesting aspect of the human mind is its ability to bring together information acquired through very different means. We see, hear, touch, smell and taste. We relate new experiences to earlier ones, make predictions and modify our understanding when something does not work out the way we expect.

For the next generation of AI systems, I see an interesting direction in exploring how we integrate language models with perception, memory and verifiable feedback. Could we train a system not just to describe what it sees but also to anticipate what might happen if it intervenes, and to revise its representation when the outcome differs from its prediction?

## An experiment in perceptual learning

One way to explore this question would be to construct a simulated laboratory in which a model diagnoses simple electronic circuits using waveforms and textual descriptions. A model might initially observe an unfamiliar circuit producing an abnormal signal. It could then request another measurement or alter a permitted simulation parameter and observe the resulting change.

![Proposed research experiment. An AI system observes a simulated circuit, predicts an outcome, selects an intervention and receives a new observation. The diagram represents a hypothesis, not an implemented result.](../../assets/cognition/research-loop.svg)

Three variants could be compared under a common evaluation protocol:

- **Language only:** Read textual descriptions of circuits, operating conditions and faults.
- **Multimodal:** Use the same descriptions along with waveform observations.
- **Interactive:** Use the same modalities alongside a bounded set of simulated interventions, with feedback from the resulting observations.

The essential comparison would be performance on held-out circuit configurations, faults and noise conditions rather than on familiar examples. It would be interesting to measure not only diagnostic accuracy but also the model's uncertainty, the number of measurements it needs to reach a conclusion and the computational cost of the process. Keeping the model capacity, training and evaluation budgets comparable where feasible would help isolate the contribution of each source of information.

If the interactive system were more effective on unfamiliar configurations, that would be evidence that experience-based feedback can improve transfer in this particular task. If not, we would have to reconsider which types of observations and interactions actually contribute to learning. Such a result would say little by itself about consciousness or human-like understanding, but it could tell us something useful about the systems we build.

I am curious to see what further research into human cognition could offer us as engineers working on artificial intelligence. Equally fascinating is the possibility that some of the systems we build today may help us better understand the very minds that conceptualized them.

# References and further reading

1. Goldstein, A. et al. (2022). [Shared computational principles for language processing in humans and deep language models](https://www.nature.com/articles/s41593-022-01026-4). *Nature Neuroscience*, 25, 369–380.
2. Vaswani, A. et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762). NeurIPS.
3. Baddeley, A. (2012). [Working memory: theories, models, and controversies](https://doi.org/10.1146/annurev-psych-120710-100422). *Annual Review of Psychology*, 63, 1–29.
4. Lewis, P. et al. (2020). [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). NeurIPS.
5. Liu, N. F. et al. (2024). [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/). *Transactions of the ACL*, 12, 157–173.
6. Ebbinghaus, H. (1885). [Memory: A Contribution to Experimental Psychology, Chapter III](https://psychclassics.yorku.ca/Ebbinghaus/memory3.htm). English translation, 1913.
7. Goldstone, R. L. (1998). [Perceptual Learning](https://doi.org/10.1146/annurev.psych.49.1.585). *Annual Review of Psychology*, 49, 585–612.
8. Fiser, J. and Aslin, R. N. (2002). [Statistical Learning of Higher-Order Temporal Structure From Visual Shape Sequences](https://pubmed.ncbi.nlm.nih.gov/12018498/). *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 28, 458–467.
9. Radford, A. et al. (2021). [Learning Transferable Visual Models From Natural Language Supervision](https://proceedings.mlr.press/v139/radford21a.html). ICML.
10. Driess, D. et al. (2023). [PaLM-E: An Embodied Multimodal Language Model](https://proceedings.mlr.press/v202/driess23a.html). ICML.
11. Assran, M. et al. (2025). [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985). Preprint.
12. Fedorenko, E., Piantadosi, S. T. and Gibson, E. A. F. (2024). [Language is primarily a tool for communication rather than thought](https://www.nature.com/articles/s41586-024-07522-w). *Nature*, 630, 575–586.
13. Bender, E. M. and Koller, A. (2020). [Climbing towards NLU: On Meaning, Form, and Understanding in the Age of Data](https://aclanthology.org/2020.acl-main.463/). ACL.
14. Mitchell, M. and Krakauer, D. C. (2023). [The debate over understanding in AI's large language models](https://doi.org/10.1073/pnas.2215907120). *PNAS*, 120(13), e2215907120.
