---
title: "The most powerful computer in the universe has never had a blueprint. We are making one now."
subtitle: "Existential Hope in Practice"
author: "Existential Hope"
date: "2026-11-04"
url: "https://theexistentialhope.substack.com/p/the-most-powerful-computer-in-the"
---

In the ***Existential Hope in Practice*** essay series, our fellows write about concrete ideas and practical examples of how to build a great future.

---

# **The most powerful computer in the universe has never had a blueprint. We are making one now.**

**By Sven Truckenbrodt**

[![](https://substackcdn.com/image/fetch/$s_!G6gc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7eb6b8c3-6f9c-47f4-94b1-92fdb759703f_1600x1024.jpeg)](https://substackcdn.com/image/fetch/$s_!G6gc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7eb6b8c3-6f9c-47f4-94b1-92fdb759703f_1600x1024.jpeg)

**In brief:**

- Human brains do not get enough credit for how awesome they are. They are responsible for every element of human culture and technology — including language and the internet, which we are using right now to transmit these thoughts from my brain to yours.
- Human brains perform exceptionally diverse computations on miniscule energy budgets, compared to modern in silico hardware. If we could replicate the brain’s computational architecture, it would lead to orders of magnitude more useful AI.
- Mapping the brain on the molecular scale will teach us what is actually causing a host of neuropsychiatric disorders — and, hopefully, finally inspire the first cures.

---

## How do brains make flies walk and humans talk?

In 2024, neuroscientists [made a fruit fly walk](https://www.nature.com/articles/s41586-024-07763-9). This is a first because the fly in question was not flesh and hemolymph but a computational model based on the [first complete circuit map of a fruit fly’s brain](https://www.nature.com/articles/s41592-021-01330-0), its “connectome”. To the surprise of many sceptics, this model could be made to recapitulate remarkably complex behavior, from feeding to walking and grooming — recently strikingly visualized by [Eon Systems](https://eon.systems/updates/weve-uploaded-a-fruit-fly). Mapping brains is called “connectomics” because we map every single connection between neurons — the synapses that transmit information. In the case of the fruit fly connectome, this meant tracing 139,255 neurons with 54.5 million synaptic connections — requiring years of effort by an international consortium and tens of millions of dollars in funding.

But why go to all this effort? Why map the brain? For me, there are at least two compelling reasons: compute and cures.

## Hope for compute

Human brains compute on just 20 Wh of energy — equivalent to the energy consumption of a standard light bulb. Training GPT-4 consumed about 50 GWh of energy — sufficient to power a human brain for 300,000 years! Julie Tsen and Jordan Poppenk used fMRI in 2020 to estimate that [we think at least 400 complex thoughts per waking hour](https://www.nature.com/articles/s41467-020-17255-9), by tracking brain meta-state transitions (or “thought worms”). At an estimated 2.5 Wh per equivalent AI “thought”, you can run a mere 8 AI queries per hour on the 20 Wh energy budget of the human brain. And the cost of complex queries requiring reasoning chains in AI is [going up, not down](https://fortune.com/2026/05/22/microsoft-ai-cost-problem-tokens-agents/)! How could mapping the brain help close that gap?

**The brain is a hardware problem.** The brain served as inspiration for major breakthroughs in computing, from SNNs (spiking neural networks) as the algorithmic foundation for most neuromorphic computers to reinforcement learning for LLM post-training optimization. How do we continue that cross-fertilization? Richard Sutton — the Turing Award winning godfather of computational reinforcement learning — gives us a hint by summing up 70 years of AI research in his [Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html):

> “Seeking an improvement that makes a difference in the shorter term, researchers seek to leverage their human knowledge of the domain, **but the only thing that matters in the long run is the leveraging of computation.”**

In other words: progress is made by scaling raw computational power. This is a bit worrying because [Moore’s Law no longer holds](https://www.nature.com/articles/s41928-017-0005-9) universally — we are running out of ways to scale. But there is existence proof that hardware can keep scaling orders of magnitude more: the brain! This may not be the brute-force scaling of cramming more transistors onto a chip we are used to but a more sustainable “doing more with less” kind of scaling, too. What we need is a brain blueprint — and the circuit diagram of the connectome is just the starting point. We also need to know how the logic of how information is changed — computed — as it flows through the circuit. [Logic gates](https://xkcd.com/2497/) are the fundamental building blocks of all computational circuits and they can be built out of almost anything — [including crabs](https://arxiv.org/abs/1204.1749) (if you had the means, you could run the video game cult classic Doom on about 16 billion crabs). We now have the technology to map this circuit logic of the brain by incorporating molecular data into brain mapping (more on that later).

[![Logic Gates](https://substackcdn.com/image/fetch/$s_!BM3I!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F74039c65-5f16-464e-89b1-ddf6813359e3_430x333.png "Logic Gates")](https://substackcdn.com/image/fetch/$s_!BM3I!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F74039c65-5f16-464e-89b1-ddf6813359e3_430x333.png)

Image credit: xkcd

[![r/theydidthemath - [REQUEST] How many of these crabs would it actually take to (very slowly) run Doom?](https://substackcdn.com/image/fetch/$s_!tzX1!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2a993fb8-2ae4-4261-84af-b37e40578ebb_640x904.jpeg "r/theydidthemath - [REQUEST] How many of these crabs would it actually take to (very slowly) run Doom?")](https://substackcdn.com/image/fetch/$s_!tzX1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2a993fb8-2ae4-4261-84af-b37e40578ebb_640x904.jpeg)

## Hope for cures

For most of human history, finding cures to diseases has relied on trial and error. We now understand how cells and organisms work and can take an informed approach towards devising cures for almost all diseases in almost all organ systems — except for the brain. Indeed, we have never cured a single brain disorder! The cost in human suffering is unquantifiable but the global economic cost of neuropsychiatric conditions is an indicator — it exceeds 5 trillion USD annually (more than cardiovascular disease and cancer combined). While understanding is not required to develop a successful drug — we also still don’t really understand how general anaesthesia works, for example — what we really need is a molecular map of the brain.

**Curing connectopathies needs connectomics.** Many of the most severe neuropsychiatric disorders — including depression, dementia, schizophrenia, OCD, ADHD and autism — are “connectopathies”, disorders of the connectome. We have investigated these disorders at every level — environment, genetics, behavior and function — and come away without a cure and, more often than not, without even a clear mechanistic model for what causes these disorders. By process of elimination, the solution must lie at the one level we have not been able to explore — the connectome.

---

[Subscribe now](https://theexistentialhope.substack.com/subscribe?)

---

## How we map the brain

**The brain is like an onion: it has layers.** On the first layer, we have been documenting behavior as the output of brain computation by simple observation for millennia. One layer down, we have monitored brain activity via electrical readouts since 1875 and via fMRI since the 1990s. The next layer deeper, we have been studying the brain circuits producing these activity patterns using electron microscopy since the 1970s — this technology gave us the fruit fly connectome.

**Molecular brain mapping.** What we have been missing, however, is the deepest, the foundational layer — the molecular machinery actually [producing the brain’s computation](https://arxiv.org/abs/2603.25713). We wouldn’t be able to fully understand how a car works simply by observing it move down the road (behavior) or watching the flashing lights on the control panel (activity) — not even by taking apart the engine (structure/circuit). We actually need to know the chemistry of combustion and batteries — the molecular layer. We have never been able to link this critical molecular layer with the other layers in brain mapping — until now. In 2025, [LICONN](https://www.nature.com/articles/s41586-025-08985-1) and [E11 Bio’s PRISM](https://www.e11.bio/blog/prism) were introduced. These technologies use [expansion microscopy](https://news.mit.edu/2025/brief-history-expansion-microscopy-0423), a method where a brain is expanded physically 10-fold and more to improve resolution and visualize details at synaptic scale. Unlike electron microscopy — the only way to image connectomes until now — expansion microscopy relies on optical imaging. This now gives us access to the full rainbow of fluorescence-based tools we have been using for decades to investigate biological function at the molecular level.

[![](https://substackcdn.com/image/fetch/$s_!tj0o!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2adf8174-01bc-44a7-a717-df70111ca6d9_2498x1270.webp)](https://substackcdn.com/image/fetch/$s_!tj0o!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2adf8174-01bc-44a7-a717-df70111ca6d9_2498x1270.webp)

Image credit: E11 Bio

## Biology computes better

*In silico* computers are certainly better at flawless recall, error-free repetitive execution and raw number-crunching than the human brains that built them. However, I would argue that human brains remain the most remarkable computational engines in the known universe, far exceeding the capabilities of our thinking machines.

**Heuristic learning & creative reasoning.** Machine learning algorithms require millions of instances of training data to distinguish a cookie from a dog — a distinction a human child learns from a handful of experiences. As leading AI researchers and neuroscientists, including Yann LeCun and Anthony Zador, [noted in 2023](https://www.nature.com/articles/s41467-023-37180-x):

> “[The] inability to handle scenarios that have not appeared in the training data is a significant challenge to widespread reliance on AI systems.”

[![](https://substackcdn.com/image/fetch/$s_!5QkD!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbe1be634-c38a-40d6-9501-f25a321c4bfe_700x700.jpeg)](https://substackcdn.com/image/fetch/$s_!5QkD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbe1be634-c38a-40d6-9501-f25a321c4bfe_700x700.jpeg)

Brains remain unmatched in feats of creativity, invention and even basic tasks of orientation and movement in space — a versatility often summarized as “general intelligence”. Brains are not only extremely versatile but able to adapt to novel, previously unknown scenarios and — critically, and perhaps uniquely so — to engineer novel, previously unknown ways of interacting with reality.

**Simple scaling won’t get us there.** It is a commonly expressed belief that AI will inevitably scale towards “artificial general intelligence” (AGI), with human-like and even super-human capabilities. It is worth noting that AGI is not always a well-defined term and often touted in the context of massive fundraising endeavors and that [some skepticism](https://abundance.institute/our-work/the-ai-technopanic-and-its-effects) may be warranted. Computing machines developing more super-human capabilities is pretty much a given but the question is whether this is remarkable or useful — arguably, my pocket calculator displays certain super-human capabilities (at least from my math-challenged perspective). The open question is whether these capabilities will match or exceed our human ability to devise novel ways of interacting with and manipulating reality. A competing minority opinion — expressed by leading AI researchers such as Yann LeCun — is that current approaches are [fundamentally unsuited](https://medium.com/@kanishks772/yann-lecuns-1-billion-bet-against-the-ai-consensus-0123abef662c) for scaling towards such an incarnation of AGI (or matching brains in solving even simple problems such as orientation and movement in space).

## The connectomic age

I believe that studying the brain will lead to a virtuous cycle: enabling new computational technology that will, in turn, allow us to unlock more of the brain’s secrets. What could a world look like where we get this right?

**Working with AI sustainably and equitably.** If we learn from the brain how to build orders of magnitude more energy-efficient computers, it would lead to a world where AI is both more sustainable and more democratized. Energy is the main bottleneck that strains our resources and locks much of frontier AI research away at well-funded companies. We could stop worrying about local data centers driving up consumer energy costs and enable a more decentralized market and research landscape.

**Safe technological advancement.** If we learn from the brain how to replicate fast and reliable heuristic algorithms, we would finally see self-driving cars and embodied AI systems navigate the physical space they share with us reliably and safely. A fly’s brain the size of a grain of salt solves these problems and runs on the energy contained in a grain of rice for a year! Energy efficient miniaturized computers would also allow us to build smart wearable and implantable devices that monitor our biological functions to serve as early warning systems for disease while running on a single battery charge for a lifetime.

**Health and well-being.** Once we figure out what is actually going wrong in the connectome during neuropsychiatric disease, we will rapidly develop new ideas for cures. Using our knowledge of the brain’s blueprint, we could also target the delivery of these cures and other interventions — such as brain-computer interfaces (BCIs), enabling direct interfacing with AI — to maximize their effect while minimizing risks to the brain’s fragile architecture.

I don’t know if any predictions I made here will come true. But wisdom and experience tell us: “You never know what you learn from a connectome until you map it.” This was true for the remarkable surprises of the fly connectome and it will be true for the first human connectome. If anything, I’m looking forward to a future that will exceed the predictions I was able to envision here.

---

[Subscribe now](https://theexistentialhope.substack.com/subscribe?)

---

### About the author

**[Sven Truckenbrodt](https://www.linkedin.com/in/sven-truckenbrodt-732b0023a/)** is a scientist and inventor pioneering molecular brain mapping based on advanced expansion microscopy technology. Sven currently leads the Molecular Brain Mapping research group at the MRC Laboratory of Molecular Biology in Cambridge, UK. His lab leverages multimodal imaging, AI, and behavioral paradigms to probe the brain’s “hidden connectome” beyond the wiring diagram and understand how synaptic circuit architecture results in biological computation. Previously, Sven co-invented the neural barcoding technology PRISM as Lead Scientist Molecular Connectomics at E11 Bio, a Focused Research Organization (FRO) dedicated to scaling up connectomics to whole mammalian brains. Beyond Sven’s deep background in synaptic physiology and expansion microscopy technology development, he also holds an MA in History and Literature, informing his approach to science through heuristic methodology and driving his interest in how the brain produces culture, art, and technology.

---

Thanks for reading Existential Hope!

[Share](https://theexistentialhope.substack.com/p/the-most-powerful-computer-in-the?utm_source=substack&utm_medium=email&utm_content=share&action=share)
